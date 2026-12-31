# Data Privacy Skill

This skill ensures that the microservice respects data privacy regulations (GDPR, CCPA) and follows the principle of **privacy by design**.

## 1. PII Identification

Identify any fields that contain Personally Identifiable Information (PII):
- Names, Email addresses, Phone numbers.
- IP addresses, Device IDs.
- Location data.
- Financial or health information.

## 2. PII in Logs (Masking)

**Never log PII in plain text.** Use a masking approach at the logging layer.

### Rule: Masking by Annotation
Use a custom `@Mask` annotation on DTO fields and a corresponding Jackson `JsonSerializer` or a Logback/Log4j2 pattern converter to mask these fields.

```java
@Target({ElementType.FIELD, ElementType.METHOD, ElementType.RECORD_COMPONENT})   // record components propagate to the accessor/field Jackson reads
@Retention(RetentionPolicy.RUNTIME)
public @interface Mask {}   // marker only — no @JsonSerialize, so the ObjectMapper writing API responses ignores it

public record UserProfile(
    String id,
    @Mask String email,
    @Mask String phoneNumber
) {
    // A Jackson serializer never runs for `log.info("{}", profile)` — that calls toString(), the usual way PII reaches logs.
    @Override public String toString() { return "UserProfile[id=" + id + "]"; }
}
```

> Do not register `@Mask` on the ObjectMapper that serializes real API responses — it would mask what clients legitimately receive.
> Use it with a dedicated mapper for log / audit output, and keep PII records' `toString()` free of PII.

```java
// Dedicated mapper for log / audit output only — the only place @Mask takes effect
ObjectMapper logMapper = JsonMapper.builder()
    .annotationIntrospector(new JacksonAnnotationIntrospector() {
        @Override
        public Object findSerializer(Annotated a) {
            return a.hasAnnotation(Mask.class) ? MaskingSerializer.class : super.findSerializer(a);
        }
    })
    .build();
```

> The snippets use Jackson 2 (`com.fasterxml.jackson`, Spring Boot 3.x). **Boot 4 note:** Boot 4 defaults to
> Jackson 3 (`tools.jackson` packages, `ValueSerializer` instead of `JsonSerializer`); port the same idea.

#### Jackson Masking Implementation
```java
public class MaskingSerializer extends JsonSerializer<String> {
    @Override
    public void serialize(String value, JsonGenerator gen, SerializerProvider serializers) throws IOException {
        if (value == null) {
            gen.writeNull();
            return;
        }
        gen.writeString(value.replaceAll(".(?=.{4})", "*"));
    }
}
```

The default shows the last 4 characters. For short or highly identifying values (a 4-character value is shown in full;
an e-mail's last 4 characters are rarely sensitive but a short name is), mask first-character style instead:
`value.isEmpty() ? value : value.charAt(0) + "***"`.

## 3. PII in Database (Encryption)

Sensitive PII should be encrypted at rest. Use **JPA Attribute Converters** with a secure key management system (AES-256).

The converter must use authenticated encryption — never `Cipher.getInstance("AES")`, which means ECB mode
(identical plaintexts give identical ciphertexts, no integrity):

- **Algorithm:** `AES/GCM/NoPadding` with a 256-bit key and a 128-bit tag.
- **IV:** a fresh random 96-bit IV from `SecureRandom` for **every** value; never reuse an IV with the same key.
- **Stored format:** `<keyVersion>:<base64(iv || ciphertext+tag)>`, so old rows stay readable after rotation.
- **Keys:** fetched from a KMS / Vault (envelope encryption: a data key wrapped by a master key), never from
  `application.yaml` or the image.
- **Prefer a vetted library** (e.g. Google Tink `Aead`, or your KMS client's encryption SDK) over hand-written `Cipher` code.
  The verified hand-written `EncryptionConverter` and its `FieldKeyProvider` port are in [`data-privacy/field-encryption.md`](./data-privacy/field-encryption.md).

```java
@Entity
public class UserEntity extends BaseEntity {          // persistence §1: version + audit columns, assigned UUID v7 id
    @Id private UUID id;

    @Convert(converter = EncryptionConverter.class)
    private String email;
}
```

**Key Rotation**: Ensure your `EncryptionConverter` supports multiple key versions to allow for background migration/rotation.

**Searchability**: randomised AES makes the column impossible to query or index (`WHERE email = ?` finds nothing). If you must look records up by an encrypted
field, store a separate deterministic **blind index** (an HMAC of the normalised value, with its own key) in an indexed column and query that.

## 4. Right to be Forgotten (Deletion/Anonymization)

Implement a mechanism to handle data deletion requests. Use a **Deletion Coordinator** pattern:

1. **Trigger**: Receive a `UserDeletedEvent` (see messaging).
2. **Phase 1 (Sync)**: Mark user as `DELETED`, scramble PII fields in the main DB.
3. **Phase 2 (Async)**: Trigger background jobs to purge audit logs, backups, and secondary stores.
4. **Finalize**: Emit `UserPurgedEvent` once all data traces are removed.

Places PII survives a plain delete — cover each one:

- **Soft-deleted rows** (`persistence` §1): the row stays, so scrub/anonymise its PII columns.
- **Audit columns** (`createdBy` / `updatedBy`): store an opaque subject id, never a name or e-mail, so they need no scrubbing.
- **Outbox rows** (`messaging` §3): payloads are kept until the retention job runs — keep events PII-free, or purge
  the subject's rows.
- **Broker topics**: retention (or compaction) keeps every event for days or forever; you cannot edit a record.
  Keep events ids-only, or encrypt PII per subject and delete the key (crypto-shredding).

## 5. Data Retention (TTL)

Define and enforce data retention periods.
- Use **TTL (Time To Live)** on database rows where supported (e.g., DynamoDB, Redis).
- Use a **Scheduled Job** (see spring-boot-conventions) to purge expired data from SQL databases.

## 6. Data Access Auditing

Every access to PII should be logged.
- Use the observability skill to ensure that "who accessed whose data" is captured in audit logs.

## 7. Templates

Every class below is rendered into a service and gated (unit tests, JaCoCo, PIT) by `tools/render-java-proof.sh`; the
Hibernate attribute conversion runs against Postgres in its `--with-it` step. Target package `privacy/`.

- Encryption (§3): [`FieldKeyProvider`](../assets/data-privacy/FieldKeyProvider.java.tmpl) (the KMS port, including the blind-index key), [`PropertiesFieldKeyProvider`](../assets/data-privacy/PropertiesFieldKeyProvider.java.tmpl) + [`EncryptionProperties`](../assets/data-privacy/EncryptionProperties.java.tmpl) (keys from `privacy.encryption.keys.<version>` and `privacy.encryption.blind-index-key`, base64 256-bit, injected from env / a Secret, never committed; fails at startup on a missing or wrongly sized key), [`EncryptionConverter`](../assets/data-privacy/EncryptionConverter.java.tmpl) (AES-256-GCM, `<version>:<base64>`), [`BlindIndex`](../assets/data-privacy/BlindIndex.java.tmpl) (HMAC-SHA256 of the normalised value).
- Masking (§2): [`Mask`](../assets/data-privacy/Mask.java.tmpl), [`MaskingSerializer`](../assets/data-privacy/MaskingSerializer.java.tmpl) (last 4 characters shown), [`LogMapperFactory`](../assets/data-privacy/LogMapperFactory.java.tmpl), example record [`UserProfile`](../assets/data-privacy/UserProfile.java.tmpl).
- Retention and erasure (§4, §5): [`RetentionPurger`](../assets/data-privacy/RetentionPurger.java.tmpl) + [`RetentionJob`](../assets/data-privacy/RetentionJob.java.tmpl) + [`RetentionProperties`](../assets/data-privacy/RetentionProperties.java.tmpl) (published outbox rows and `processed_events` older than `privacy.retention.outbox`), [`ErasureCoordinator`](../assets/data-privacy/ErasureCoordinator.java.tmpl) running every [`ErasureStep`](../assets/data-privacy/ErasureStep.java.tmpl) (example [`OutboxErasureStep`](../assets/data-privacy/OutboxErasureStep.java.tmpl)) and announcing a [`SubjectErasedEvent`](../assets/data-privacy/SubjectErasedEvent.java.tmpl). Add one `ErasureStep` per store that holds the subject's PII.
- Tests (copy with their class): [`EncryptionConverterTest`](../assets/data-privacy/EncryptionConverterTest.java.tmpl), [`EncryptionWiringTest`](../assets/data-privacy/EncryptionWiringTest.java.tmpl), [`PropertiesFieldKeyProviderTest`](../assets/data-privacy/PropertiesFieldKeyProviderTest.java.tmpl), [`BlindIndexTest`](../assets/data-privacy/BlindIndexTest.java.tmpl), [`MaskingTest`](../assets/data-privacy/MaskingTest.java.tmpl), [`RetentionPurgerTest`](../assets/data-privacy/RetentionPurgerTest.java.tmpl), [`RetentionJobTest`](../assets/data-privacy/RetentionJobTest.java.tmpl), [`ErasureCoordinatorTest`](../assets/data-privacy/ErasureCoordinatorTest.java.tmpl), [`OutboxErasureStepTest`](../assets/data-privacy/OutboxErasureStepTest.java.tmpl).
- Test keys: put throwaway base64 keys in `src/test/resources/config/application.yaml` (merged with the main file, never shipped); the retention, erasure and `@Convert` paths need the persistence and messaging tables, so they are proven by the integration test.

## Do / Don't

✅ Identify PII during the design phase.
✅ Mask PII in logs by default.
✅ Use field-level encryption for sensitive data.
✅ Implement a clear data retention policy.
❌ Never use PII in cache keys or URL parameters — including path ids: address a user as
`/users/{opaqueId}`, never `/users/{email}`; look a user up by e-mail with a `POST …/search` body instead.
❌ Never log raw request/response bodies that might contain PII.
❌ Never store PII in plaintext in local development environments.
