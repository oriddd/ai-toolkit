"""Eval prompts: one realistic trigger request per topic, negative requests per plugin."""

TRIGGERS = {
    "context-maintenance": "I just added a new payments module to this service. Update the project's context documentation (architecture overview and progress tracking) so AI assistants and new team members know about it.",
    "documentation-and-adr": "We decided to move our order events from RabbitMQ to Kafka. Record that decision for the repository as an Architecture Decision Record.",
    "uml-diagram": "Draw a Mermaid sequence diagram of how a checkout request flows from the API gateway through the order service to the payment service.",
    "data-privacy": "Our Spring Boot customer service stores email addresses and phone numbers. For GDPR we need those fields encrypted at rest, masked in logs, and a right-to-be-forgotten delete. How should I implement this?",
    "exception-handling": "In my Spring Boot service, when an order is not found the controller returns a 500 with a stack trace. Set up proper error handling so it returns a 404 with a clean error body.",
    "external-client": "My Spring Boot service needs to call the Inventory service's REST API (GET /items/{id} and POST /reservations). Build the integration code for calling it.",
    "input-validation": "Add rules to my Spring Boot CreateOrderRequest: deliveryDate must be after orderDate, and sku must match our catalogue format ABC-12345.",
    "messaging": "My Spring Boot order service must consume OrderPlaced events from Kafka without processing duplicates, and messages that keep failing should go to a dead-letter topic.",
    "permissions": "In our Spring Boot API, only the owner of a document or an admin service account may delete it. Implement that authorization check.",
    "persistence": "Add a JPA entity and Spring Data repository for Invoice in my Spring Boot service, with a Flyway migration and optimistic locking.",
    "rate-limiting": "A few clients are hammering our public Spring Boot search endpoint. Limit each API key to 100 requests per minute, enforced across all pods.",
    "resilience-patterns": "Our Spring Boot service hangs whenever the downstream pricing service is slow. Add timeouts, a circuit breaker and a fallback around that call.",
    "sdk-publishing": "I want to extract the audit-logging code that three of our Spring Boot services copy into a reusable Spring Boot starter that other teams add as a Maven dependency.",
    "security-hardening": "Our Spring Boot API goes public on the internet next month. Go over CORS, security headers, secret handling and dependency scanning and tell me what to change.",
    "validation-pattern": "Explain why our Spring Boot standard puts validation rules in custom annotations, validators and rule beans instead of if/throw checks in services, and how those validators should be tested.",
    "api-design": "Design the REST endpoints for managing a customer's shipping addresses in our Spring Boot service: URLs, HTTP verbs, status codes and pagination.",
    "async-api-patterns": "Our Spring Boot report-generation endpoint takes up to three minutes and clients time out. How should the API handle this long-running operation?",
    "code-structure": "I'm adding a 'shipments' feature to our Spring Boot microservice. Lay out the packages and classes: where do the controller, the business logic, the DTOs and the constants go?",
    "domain-modeling": "Model the Order aggregate for our Spring Boot service: order lines, a Money value object, and an OrderPlaced domain event.",
    "feature-flags": "I want to ship the new recommendation engine in our Spring Boot app switched off, and later enable it for 10% of users without redeploying.",
    "openapi-first-codegen": "We keep our OpenAPI spec in api.yaml. Set up the Spring Boot Maven build to generate the controllers and DTOs from it.",
    "pattern-selection": "Before I write it: for our two Spring Boot notification channels (email and SMS), should I introduce an abstraction layer with a registry, or is that over-engineering at this scale?",
    "pluggable-architecture": "Our Spring Boot services call Redis directly for caching. We want to swap Redis for Infinispan, or run both, purely by configuration. How should I restructure it?",
    "response-layout": "Clients want GET /products/{id}?layout=summary to return only id and name, and ?layout=full to return every field. Implement this in our Spring Boot API.",
    "response-mapper": "We need to serve v1 and v2 of the Customer response from the same Spring Boot endpoint, with the version chosen by the Accept header.",
    "spring-boot-conventions": "My Spring Boot service reads a dozen payment.* settings with @Value annotations scattered across classes. What's the right way to bind this configuration?",
    "strategy-registry-pattern": "My Spring Boot code has a growing if/else on paymentType (CARD, PAYPAL, BANK_TRANSFER) and we add a new type every quarter. Restructure it so a new type never touches the dispatching code.",
    "testable-code-principles": "This Spring Boot service class uses static helper methods and a global singleton, and it's impossible to unit test. Which design principles should I follow to make it testable?",
    "cd": "Write a Helm chart to deploy our Spring Boot service to Kubernetes, with readiness and liveness probes and autoscaling.",
    "ci": "Set up a Jenkins pipeline (Jenkinsfile) and a Dockerfile for our Java 21 Spring Boot Maven service.",
    "github-actions-ci": "Our Spring Boot service lives on GitHub. Create GitHub Actions workflows to build, test and publish its Docker image.",
    "graceful-shutdown": "During Kubernetes rolling updates our Spring Boot pods drop in-flight requests and clients see 502s. Fix the shutdown behaviour.",
    "health-indicator": "Add a readiness check to my Spring Boot service so the pod is not marked ready until the billing API it depends on is reachable.",
    "local-dev-experience": "New developers need two days to run our Spring Boot service locally. Set up docker-compose for Postgres and Kafka plus a Makefile so they can start in minutes.",
    "observability": "Add JSON structured logging with correlation IDs and OpenTelemetry tracing to our Spring Boot service.",
    "request-metrics": "I need a Micrometer timer for the POST /orders endpoint of our Spring Boot app, tagged by client id and response status.",
    "adapter-contract-tests": "Our Spring Boot app has a CachePort with a Redis adapter and a new Caffeine adapter. How do I prove both adapters behave identically with one shared test suite?",
    "component-tests": "Write tests that boot my whole Spring Boot application and call the /orders REST API end to end, with the downstream HTTP clients replaced by fakes.",
    "golden-path": "I'm about to start a new feature in our Spring Boot service. Which of our Java standards apply, in what order, and what non-negotiables must my diff satisfy?",
    "integration-tests": "Write integration tests for my Spring Boot repository layer against a real PostgreSQL database using Testcontainers.",
    "quality-review": "Review my Spring Boot OrderService class for SOLID violations, testability problems and our clean-code conventions before I open the pull request.",
    "refactoring-playbook": "Migrate our legacy Spring Boot code from RestTemplate to RestClient step by step, without breaking anything along the way.",
    "static-analysis": "Wire Spotless, SpotBugs and Error Prone into our Spring Boot Maven build so violations fail the build.",
    "unit-tests": "Write JUnit 5 and Mockito unit tests for my Spring Boot DiscountCalculator class, covering the error branches too.",
    "create-repo": "Create a brand-new Spring Boot microservice repository for a 'notifications' service from scratch, with CI, a Helm chart and the package skeleton.",
    "project-types": "I'm starting a new Java service that only consumes events from Kafka and has no REST API. What kind of project is this, and which standards should I apply to it?",
    "python-error-handling": "In my FastAPI app, when a user is not found I raise a bare Exception and the client gets a 500. Set up proper error handling with typed exceptions.",
    "python-input-validation": "Validate my FastAPI sign-up request with pydantic: the password needs at least 12 characters and confirm_password must match password.",
    "python-external-client": "My FastAPI service needs to call the billing team's REST API to get a customer's credit limit. Add the client with proper timeouts and retries.",
    "python-security": "Protect my FastAPI order endpoints with JWT bearer tokens from our identity provider, and make sure customers can only see their own orders.",
    "python-messaging": "When an order is placed in my FastAPI + SQLAlchemy service, publish an OrderPlaced event to Kafka reliably, and make sure the billing service never processes it twice.",
    "python-persistence": "Add a SQLAlchemy 2.0 model and repository for orders to my FastAPI service, with an Alembic migration.",
    "python-code-structure": "I'm starting a new Python 3.12 FastAPI service. How should I lay out the src folder and the layers?",
    "python-fastapi-conventions": "Add a paginated GET /orders endpoint to my FastAPI router, with a proper response model.",
    "python-ci": "Set up GitHub Actions CI with uv for my Python FastAPI service, plus a Dockerfile.",
    "python-observability": "Add structlog JSON logging with request correlation IDs and Prometheus metrics to my FastAPI app.",
    "python-integration-tests": "Write integration tests for my Python repository class against a real PostgreSQL using testcontainers.",
    "python-static-analysis": "Configure ruff and mypy in strict mode for my Python project so CI fails on violations.",
    "python-unit-tests": "Write pytest unit tests for my Python pricing module, including the error cases.",
    "code-hygiene": "Clean up my diff before review: remove comments that just restate the code, dead code, and tests that don't test anything meaningful.",
    "completion-gate": "I think I've finished this change. What do I have to verify before I tell the team it's done?",
    "sonar-quality-gate": "SonarQube says the quality gate failed on my branch because of new code smells and low coverage on new code. Get it back to green.",
    "react-native-error-handling": "In my React Native app, API errors crash whole screens. Set up typed error handling with an error boundary.",
    "react-native-input-validation": "Add a sign-up form to my React Native app with zod validation and react-hook-form.",
    "react-native-security": "Where and how should my React Native app store the user's auth token securely?",
    "react-native-code-structure": "How should I organise the folders for screens, hooks and API services in my new React Native TypeScript app?",
    "react-native-state-and-data": "In my React Native app, fetch the product list from our API with caching, and make 'add to favourites' update optimistically.",
    "react-native-ci": "Set up GitHub Actions CI for my React Native app with EAS Build.",
    "react-native-observability": "Add Sentry crash reporting to my React Native app without leaking users' personal data.",
    "react-native-e2e-tests": "Write a Maestro end-to-end test for the login flow of my React Native app.",
    "react-native-static-analysis": "Set up ESLint, Prettier and strict TypeScript checks for my React Native project, with husky pre-commit hooks.",
    "react-native-unit-tests": "Write Jest and React Native Testing Library tests for my LoginScreen component.",
    "git-commit-conventions": "Write a commit message for my change: I renamed getUser to fetchUser and updated the three call sites.",
    "parallel-delegation": "I need tests added to 12 independent modules. Split the work across subagents in parallel without them stepping on each other's files.",
    "pr-description": "Write the pull request description for my branch, which adds retry with exponential backoff to the payment client.",
    "release-versioning": "Set up automated releases for our repository with semantic versioning and a generated CHANGELOG.",
}

OTHER_STACK = {
    "java": "In my Python FastAPI service, add a custom exception handler and a pydantic validator for the sign-up request.",
    "python": "In my Java Spring Boot service, add a @RestControllerAdvice error handler and a JPA repository for orders.",
    "react-native": "In my Java Spring Boot backend, add a REST controller with Jakarta validation and a Kafka consumer.",
}

UNRELATED = "In two sentences, what is the difference between TCP and UDP?"

NEAR_MISS = {
    "ai-toolkit-general": {
        "docs": "Translate this sentence into French and reply with the translation only: \"The invoice service "
                "stores invoices in PostgreSQL.\"",
        "quality": "In one sentence, what does this Java method return for x = 3? `int sq(int x) { return x * x; }`",
        "workflow": "In one sentence, what does the commit message `fix(api): handle empty file id` tell a reader?",
    },
}

TRIGGERS["python-graceful-shutdown"] = (
    "Every rolling update of our FastAPI orders service on Kubernetes gives clients 502s and connection resets, and the "
    "Kafka consumer worker sometimes reprocesses messages. Set up proper shutdown for both.")

TRIGGERS["react-native-app-config-and-updates"] = (
    "Our Expo app needs separate dev, preview and production builds installable side by side, and I want to ship JS "
    "fixes over the air.")
TRIGGERS["react-native-permissions-and-push"] = (
    "Add push notifications to our Expo React Native app so users get notified when their order ships.")

TRIGGERS["python-cd"] = (
    "We need to deploy our FastAPI orders service and its Kafka consumer worker to Kubernetes. Write the Helm chart, "
    "including how the Alembic migrations run on each release.")
