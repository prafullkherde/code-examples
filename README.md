# Code examples

**All times are in India Standard Time (IST, Asia/Kolkata).**

Small, well-documented, tested code examples built from daily code
discoveries. Each example has a focused implementation with a matching
learning README, runnable source, tests, and source metadata.

New lessons use explicit tracks:

- [`ui-lessons/`](ui-lessons/README.md) — Angular, React, Next.js, and shared UI.
- [`ai-lessons/`](ai-lessons/README.md) — AI application and operations patterns.
- [`architecture-lessons/`](architecture-lessons/README.md) — system and solution architecture.
- [`roadmap-lessons/`](roadmap-lessons/) — Java and Python syllabus lessons.
- [`platform-lessons/`](platform-lessons/README.md) — Docker and Kubernetes concepts and capstones.

Legacy dated lessons remain in their original locations during the migration
phase. New publishing must use the canonical track directories.

Lesson labels distinguish the learning level:

- **Conceptual** lessons model an idea with small, framework-free code.
- **Framework-specific** lessons use a framework package or runtime.
- **Capstones** run a real application or deployment-oriented workflow.

The first runnable framework capstone is
[Angular SSR: server rendering and browser boundaries](ui-lessons/angular/2027-01-01-ssr-capstone/angular-ssr-capstone/README.md).
Conceptual lessons remain useful, but they should not be read as substitutes
for a real framework application.

See [MIGRATION.md](MIGRATION.md) for the legacy-to-canonical path mapping.

This repository is licensed under the [MIT License](LICENSE). Discovered
upstream repositories and their source files may have separate licenses;
verify provenance and licensing before reuse.



## UI lessons

- [2027-01-01 — Angular SSR capstone: server rendering and browser boundaries (Angular: framework capstone)](ui-lessons/angular/2027-01-01-ssr-capstone/angular-ssr-capstone/README.md)
- [2026-12-16 — Ivy‑style Rendering Demo (Angular: Ivy rendering and incremental DOM)](examples/2026-12-16-21-00-angular-ivy-rendering-and-incremental-dom-66937592/README.md)

- [2026-12-17 — Default vs OnPush Change Detection Demo (Angular: Default and OnPush change detection)](examples/2026-12-17-06-02-angular-default-and-onpush-change-detection-34b1b585/README.md)
- [2026-12-17 — Zone‑less async rendering example (Angular: Zone.js and async change detection)](examples/2026-12-17-06-05-angular-zone-js-and-async-change-detection-bf0f28ec/README.md)
- [2026-12-17 — Signals-based Reactivity Lesson (Angular: Signals-based reactivity)](examples/2026-12-17-06-08-angular-signals-based-reactivity-b6cfb9b9/README.md)
- [2026-12-17 — ES6 & TypeScript Type‑Safe UI Contracts (Shared: ES6 and TypeScript type-safe UI contracts)](examples/2026-12-17-06-24-shared-es6-and-typescript-type-safe-ui-contracts-a147a77e/README.md)
- [2026-12-18 — TypeScript Decorators and Metadata Boundaries (Shared: TypeScript decorators and metadata boundaries)](examples/2026-12-18-09-07-shared-typescript-decorators-and-metadata-boundaries-dec78951/README.md)
- [2026-12-18 — Angular Module Federation – Conceptual TypeScript Lesson (Angular: Angular micro-frontends with Module Federation)](examples/2026-12-18-09-09-angular-angular-micro-frontends-with-module-federation-a750b342/README.md)
- [2026-12-18 — Angular Native Federation Boundaries Lesson (Angular: Angular Native Federation boundaries)](examples/2026-12-18-09-13-angular-angular-native-federation-boundaries-768cc72c/README.md)
- [2026-12-18 — React Module Federation – In‑Memory Lesson (React: React micro-frontends with Module Federation)](examples/2026-12-18-09-23-react-react-micro-frontends-with-module-federation-944428dd/README.md)
- [2026-12-18 — In‑memory JavaScript Runtime Model for UI Developers (Shared: JavaScript values, functions, modules, and asynchronous control flow)](examples/2026-12-18-10-27-shared-javascript-values-functions-modules-and-asynchronous-control-fl-b355301d/README.md)
- [2026-12-18 — Semantic Form Builder Lesson (Shared: HTML semantics, forms, and accessible document structure)](examples/2026-12-18-14-58-shared-html-semantics-forms-and-accessible-document-structure-87c371c8/README.md)
- [2026-12-19 — CSS Layout Fundamentals in TypeScript (Shared: CSS cascade, box model, Flexbox, and Grid layout)](examples/2026-12-19-14-35-shared-css-cascade-box-model-flexbox-and-grid-layout-77b1e5be/README.md)
- [2026-12-21 — Browser Platform Boundary Lesson (Shared: Browser events, rendering, storage, and fetch boundaries)](examples/2026-12-21-15-56-shared-browser-events-rendering-storage-and-fetch-boundaries-ba80ce2d/README.md)
- [2026-12-22 — Web Accessibility Contract in TypeScript (Shared: Web accessibility and WCAG-informed UI contracts)](examples/2026-12-22-15-33-shared-web-accessibility-and-wcag-informed-ui-contracts-c65bd76c/README.md)
- [2026-12-23 — Web Performance Budgets – A TypeScript Conceptual Model (Shared: Web performance budgets and Core Web Vitals)](examples/2026-12-23-15-22-shared-web-performance-budgets-and-core-web-vitals-d10a4f0b/README.md)
- [2026-12-25 — Angular SSR & SSG Conceptual Lesson (Angular: Angular SSR and SSG with Universal or AnalogJS)](examples/2026-12-25-15-15-angular-angular-ssr-and-ssg-with-universal-or-analogjs-c4aa753d/README.md)
- [2026-12-25 — Angular‑Universal‑Analog: Simulating Server‑Side Rendering in Pure TypeScript (Angular: Angular Universal and AnalogJS rendering pipelines)](examples/2026-12-25-15-52-angular-angular-universal-and-analogjs-rendering-pipelines-6d145a28/README.md)
- [2026-12-25 — React SSR and SSG Rendering Boundaries (React: React SSR and SSG rendering boundaries)](ui-lessons/react/2026-12-25-18-39/react-react-ssr-and-ssg-rendering-boundaries-7be630ae/README.md)
- [2026-12-26 — RxJS Streams and Reactive State (Angular: RxJS streams and reactive state)](ui-lessons/angular/2026-12-26-13-41/angular-rxjs-streams-and-reactive-state-bfca54c5/README.md)
- [2026-12-26 — NgRx Component Store vs Global Store (Angular: NgRx and Component Store patterns)](ui-lessons/angular/2026-12-26-15-24/angular-ngrx-and-component-store-patterns-fe575b87/README.md)
- [2026-12-27 — NGXS‑style State Management Lesson (Angular: NGXS state and action patterns)](ui-lessons/angular/2026-12-27-12-14/angular-ngxs-state-and-action-patterns-3d31be87/README.md)
- [2026-12-30 — React Rendering, Hooks, and External Stores Lesson (React: React rendering, hooks, and external stores)](ui-lessons/react/2026-12-30-16-11/react-react-rendering-hooks-and-external-stores-7b441be6/README.md)
- [2027-01-01 — React Server Components – Conceptual TypeScript Lesson (React: React Server Components and client boundaries)](ui-lessons/react/2027-01-01-12-19/react-react-server-components-and-client-boundaries-cc31cff8/README.md)
- [2027-01-01 — React State Ownership and External Stores (React: React state ownership and external stores)](ui-lessons/react/2027-01-01-16-30/react-react-state-ownership-and-external-stores-ad9ec2ae/README.md)
- [2027-01-01 — Jest and Playwright UI testing strategy lesson (Shared: Jest and Playwright UI testing strategy)](ui-lessons/shared/2027-01-01-20-55/shared-jest-and-playwright-ui-testing-strategy-c5c4c217/README.md)
- [2027-01-02 — Build Tool Comparison Lesson (Shared: Angular CLI, Schematics, Vite, Webpack, and Nx)](ui-lessons/shared/2027-01-02-15-49/shared-angular-cli-schematics-vite-webpack-and-nx-56d185b3/README.md)
## AI lessons

- [2026-12-26 13:44 — AI-assisted engineering across the SDLC (Ai-Lessons - conceptual)](ai-lessons/2026-12-26-13-44/ai-ai-assisted-engineering/README.md)
- [2026-12-27 12:13 — Prompt and context engineering (Ai-Lessons - conceptual)](ai-lessons/2026-12-27-12-13/ai-prompt-and-context-engineering/README.md)
- [2026-12-28 17:56 — LLM fundamentals (Ai-Lessons - conceptual)](ai-lessons/2026-12-28-17-56/ai-llm-fundamentals/README.md)
- [2026-12-29 17:09 — NumPy arrays for AI data and numerical reasoning (Ai-Lessons - conceptual)](ai-lessons/2026-12-29-17-09/ai-numpy-foundations/README.md)
- [2026-12-30 16:45 — pandas data preparation for AI workflows (Ai-Lessons - conceptual)](ai-lessons/2026-12-30-16-45/ai-pandas-data-preparation/README.md)
- [2027-01-01 12:18 — scikit-learn estimators, pipelines, and evaluation (Ai-Lessons - conceptual)](ai-lessons/2027-01-01-12-18/ai-scikit-learn-basics/README.md)
- [2027-01-01 20:58 — PyTorch tensors, modules, and training boundaries (Ai-Lessons - conceptual)](ai-lessons/2027-01-01-20-58/ai-pytorch-tensors/README.md)
- [2027-01-02 16:19 — Transformer inference and model-tokenizer boundaries (Ai-Lessons - conceptual)](ai-lessons/2027-01-02-16-19/ai-transformers-inference/README.md)
## Architecture lessons

- [2026-12-26 13:45 — System context and C4 boundaries (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-26-13-45/architecture-system-context/README.md)
- [2026-12-26 16:24 — System context and C4 boundaries (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-26-16-24/architecture-system-context/README.md)
- [2026-12-27 07:35 — Bounded contexts and ownership (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-27-07-35/architecture-bounded-contexts/README.md)
- [2026-12-27 12:19 — API contracts and compatibility (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-27-12-19/architecture-api-contracts/README.md)
- [2026-12-27 16:33 — Architecture decision records (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-27-16-33/architecture-adrs/README.md)
- [2026-12-28 18:26 — Failure modes and graceful degradation (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-28-18-26/architecture-failure-modes/README.md)
- [2026-12-29 17:46 — Observability and correlation (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-29-17-46/architecture-observability/README.md)
- [2026-12-30 17:13 — Security and trust boundaries (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-30-17-13/architecture-security-boundaries/README.md)
- [2026-12-31 17:36 — Scalability and capacity assumptions (Architecture-Lessons - conceptual)](architecture-lessons/2026-12-31-17-36/architecture-scalability/README.md)
- [2027-01-01 18:00 — Migration and strangler strategies (Architecture-Lessons - conceptual)](architecture-lessons/2027-01-01-18-00/architecture-migration/README.md)
- [2027-01-01 20:59 — Verification matrices and acceptance evidence (Architecture-Lessons - conceptual)](architecture-lessons/2027-01-01-20-59/architecture-verification-matrices/README.md)
## Platform lessons

- [2026-12-27 12:10 — Docker images, layers, and reproducible builds (Platform-Lessons - conceptual)](platform-lessons/2026-12-27-12-10/platform-docker-images/README.md)
- [2026-12-27 16:42 — Docker Compose service and network boundaries (Platform-Lessons - conceptual)](platform-lessons/2026-12-27-16-42/platform-docker-compose/README.md)
- [2026-12-28 18:44 — Container security, secrets, and least privilege (Platform-Lessons - conceptual)](platform-lessons/2026-12-28-18-44/platform-container-security/README.md)
- [2026-12-29 18:09 — Kubernetes workloads, deployments, and services (Platform-Lessons - conceptual)](platform-lessons/2026-12-29-18-09/platform-kubernetes-workloads/README.md)
- [2026-12-30 17:26 — Kubernetes configuration, secrets, and health probes (Platform-Lessons - conceptual)](platform-lessons/2026-12-30-17-26/platform-kubernetes-configuration/README.md)
- [2026-12-31 17:54 — Kubernetes ingress and traffic boundaries (Platform-Lessons - conceptual)](platform-lessons/2026-12-31-17-54/platform-kubernetes-ingress/README.md)
- [2027-01-01 18:23 — Kubernetes rollout, failure, and observability evidence (Platform-Lessons - conceptual)](platform-lessons/2027-01-01-18-23/platform-kubernetes-observability/README.md)
## Roadmap lessons

- [2026-12-05 15:48 — Threads in Java (Roadmap - Java)](roadmap-lessons/2026-12-05-15-48/java-threads-in-java/README.md)
- [2026-12-05 15:51 — Pipenv Basics (Roadmap - Python)](roadmap-lessons/2026-12-05-15-51/python-pipenv-basics/README.md)
- [2026-12-05 16:03 — Methods and Dunder Methods (Roadmap - Python)](roadmap-lessons/2026-12-05-16-03/python-methods-and-dunder-methods/README.md)
- [2026-12-05 17:14 — Plotly Dash – Introductory Lesson (Roadmap - Python)](roadmap-lessons/2026-12-05-17-14/python-plotly-dash-introductory-lesson/README.md)
- [2026-12-06 08:12 — Hibernate‑like In‑Memory ORM Demo (Roadmap - Java)](roadmap-lessons/2026-12-06-08-12/java-hibernate-like-in-memory-orm-demo/README.md)
- [2026-12-06 08:26 — Networking Basics in Java (Conceptual Demo) (Roadmap - Java)](roadmap-lessons/2026-12-06-08-26/java-networking-basics-in-java-conceptual-demo/README.md)
- [2026-12-06 09:00 — Binary Search Tree Basics (Roadmap - Python)](roadmap-lessons/2026-12-06-09-00/python-binary-search-tree-basics/README.md)
- [2026-12-06 10:45 — Testing in Java (Roadmap - Java)](roadmap-lessons/2026-12-06-10-45/java-testing-in-java/README.md)
- [2026-12-06 10:53 — Python Basics: Functions and Loops (Roadmap - Python)](roadmap-lessons/2026-12-06-10-53/python-python-basics-functions-and-loops/README.md)
- [2026-12-08 08:48 — Conda Basics for Beginners (Roadmap - Python)](roadmap-lessons/2026-12-08-08-48/python-conda-basics-for-beginners/README.md)
- [2026-12-08 09:26 — Documentation Basics (Roadmap - Java)](roadmap-lessons/2026-12-08-09-26/java-documentation-basics/README.md)
- [2026-12-09 06:24 — Basic Syntax in Python (Roadmap - Python)](roadmap-lessons/2026-12-09-06-24/python-basic-syntax-in-python/README.md)
- [2026-12-09 16:16 — Threading Basics (Roadmap - Python)](roadmap-lessons/2026-12-09-16-16/python-threading-basics/README.md)
- [2026-12-09 20:40 — Basics of OOP (Roadmap - Java)](roadmap-lessons/2026-12-09-20-40/java-basics-of-oop/README.md)
- [2026-12-11 12:45 — Introduction to Unit Testing with unittest (Roadmap - Python)](roadmap-lessons/2026-12-11-12-45/python-introduction-to-unit-testing-with-unittest/README.md)
- [2026-12-11 23:57 — Dependency Injection in Plain Java (Roadmap - Java)](roadmap-lessons/2026-12-11-23-57/java-dependency-injection-in-plain-java/README.md)
- [2026-12-12 12:41 — Generator Expressions (Roadmap - Python)](roadmap-lessons/2026-12-12-12-41/python-generator-expressions/README.md)
- [2026-12-12 22:34 — Java Modules (Beginner Lesson) (Roadmap - Java)](roadmap-lessons/2026-12-12-22-34/java-java-modules-beginner-lesson/README.md)
- [2026-12-16 03:25 — Simple Logging Facade Example (Roadmap - Java)](roadmap-lessons/2026-12-16-03-25/java-simple-logging-facade-example/README.md)
- [2026-12-16 12:36 — Gradle Basics in Java (Roadmap - Java)](roadmap-lessons/2026-12-16-12-36/java-gradle-basics-in-java/README.md)

- [2026-12-16 19:53 — Inheritance in Python (Roadmap - Python)](roadmap-lessons/2026-12-16-19-53/python-inheritance-in-python/README.md)
- [2026-12-17 03:46 — Basic Syntax in Java (Roadmap - Java)](roadmap-lessons/2026-12-17-03-46/java-basic-syntax-in-java/README.md)
- [2026-12-17 14:10 — Play Framework Basics (Conceptual Introduction) (Roadmap - Java)](roadmap-lessons/2026-12-17-14-10/java-play-framework-basics-conceptual-introduction/README.md)
- [2026-12-18 00:43 — File Operations (Conceptual Simulation) (Roadmap - Java)](roadmap-lessons/2026-12-18-00-43/java-file-operations-conceptual-simulation/README.md)
- [2026-12-18 10:29 — Matrix Multiplication with the `@` Operator (Roadmap - Python)](roadmap-lessons/2026-12-18-10-29/python-matrix-multiplication-with-the-operator/README.md)
- [2026-12-21 14:48 — Java JDBC Basics: Simulating a Simple Query Builder (Roadmap - Java)](roadmap-lessons/2026-12-21-14-48/java-java-jdbc-basics-simulating-a-simple-query-builder/README.md)
- [2026-12-22 14:47 — Array vs ArrayList (Roadmap - Java)](roadmap-lessons/2026-12-22-14-47/java-array-vs-arraylist/README.md)
- [2026-12-23 01:59 — Volatile Keyword in Java (Roadmap - Java)](roadmap-lessons/2026-12-23-01-59/java-volatile-keyword-in-java/README.md)
- [2026-12-23 14:26 — Testing in Python: A Beginner's Hands‑On Lesson (Roadmap - Python)](roadmap-lessons/2026-12-23-14-26/python-testing-in-python-a-beginner-s-hands-on-lesson/README.md)
- [2026-12-24 14:33 — Doctest: Embedded Testing in Docstrings (Roadmap - Python)](roadmap-lessons/2026-12-24-14-33/python-doctest-embedded-testing-in-docstrings/README.md)
- [2026-12-25 01:39 — Iterator – Simple Custom Iterator Example (Roadmap - Java)](roadmap-lessons/2026-12-25-01-39/java-iterator-simple-custom-iterator-example/README.md)
- [2026-12-25 15:29 — Bazel Basics for Java Projects (Roadmap - Java)](roadmap-lessons/2026-12-25-15-29/java-bazel-basics-for-java-projects/README.md)
- [2026-12-25 17:58 — Streams in Java (Roadmap - Java)](roadmap-lessons/2026-12-25-17-58/java-streams-in-java/README.md)
- [2026-12-26 13:13 — Math Operations in Java (Roadmap - Java)](roadmap-lessons/2026-12-26-13-13/java-math-operations-in-java/README.md)
- [2026-12-27 12:20 — pyproject.toml Basics (Roadmap - Python)](roadmap-lessons/2026-12-27-12-20/python-pyproject-toml-basics/README.md)
- [2026-12-28 15:34 — Repository Boundary Example (Roadmap - Java)](roadmap-lessons/2026-12-28-15-34/java-repository-boundary-example/README.md)
- [2026-12-29 15:19 — Variables and Scopes in Java (Roadmap - Java)](roadmap-lessons/2026-12-29-15-19/java-variables-and-scopes-in-java/README.md)
- [2027-01-01 15:29 — List Comprehensions in Python (Roadmap - Python)](roadmap-lessons/2027-01-01-15-29/python-list-comprehensions-in-python/README.md)
- [2027-01-01 21:08 — Black Formatter Basics (Roadmap - Python)](roadmap-lessons/2027-01-01-21-08/python-black-formatter-basics/README.md)
- [2027-01-02 14:57 — Pytest‑style Fixtures with unittest (Roadmap - Python)](roadmap-lessons/2027-01-02-14-57/python-pytest-style-fixtures-with-unittest/README.md)
## AI and other examples

- [2026-12-03 — Tool calling: connect a model response to a safe local function (L3 - LLM application basics)](examples/2026-12-03/openai-cookbook-model-selection-guide/README.md)
- [2026-12-04 — Log Parser (L5 - Systems languages, Go)](examples/2026-12-04/learngo-log-parser/README.md)

- [2026-12-04 10:44 — Campaign idea generation (L3 - LLM application basics)](examples/2026-12-04-10-44/campaign-idea-generation/README.md)
- [2026-12-04 11:00 — URL domain extraction (L3 - LLM application basics)](examples/2026-12-04-11-00/url-domain-extraction/README.md)
- [2026-12-04 11:25 — kNN vector search (L4 - Retrieval and agent patterns)](examples/2026-12-04-11-25/knn-vector-search/README.md)
- [2026-12-04 12:20 — Log Parser with Functions (L5 - Systems languages)](examples/2026-12-04-12-20/log-parser-with-functions/README.md)
- [2026-12-05 15:20 — Method Overloading and Overriding (Roadmap - Java)](examples/2026-12-05-15-20/roadmap-java-method-overloading-and-overriding/README.md)
- [2026-12-08 19:11 — Monte Carlo Tree Search for Tic‑Tac‑Toe (L1 - Foundational programming concepts)](examples/2026-12-08-19-11/monte-carlo-tree-search-for-tic-tac-toe/README.md)
- [2026-12-09 20:56 — SARSA Reinforcement Learning Example (L1 - Foundational programming concepts)](examples/2026-12-09-20-56/sarsa-reinforcement-learning-example/README.md)
- [2026-12-12 22:49 — MCP Tool Catalog Validation (L4 - Retrieval and agent patterns)](examples/2026-12-12-22-49/mcp-tool-catalog-validation/README.md)
- [2026-12-13 22:05 — Multi‑Source MCP Client Demo (L4 - Retrieval and agent patterns)](examples/2026-12-13-22-05/multi-source-mcp-client-demo/README.md)
- [2026-12-17 14:20 — Function Dispatch Example (L1 - Foundational programming concepts)](examples/2026-12-17-14-20/function-dispatch-example/README.md)
## Folder structure

```text
ui-lessons/
├── angular/
├── react/
├── nextjs/
└── shared/

ai-lessons/
└── YYYY-MM-DD-HH-MM/
    └── <lesson-concept>/
        ├── README.md
        ├── case-study.md
        ├── source.json
        ├── implementation source or package.json
        └── tests

architecture-lessons/
└── YYYY-MM-DD-HH-MM/
    └── <lesson-concept>/
        ├── README.md
        ├── case-study.md
        ├── source.json
        ├── implementation source or package.json
        └── tests or src/


roadmap-lessons/
└── YYYY-MM-DD-HH-MM/
    └── <language>-<lesson-concept>/
        ├── README.md
        ├── source.json
        ├── implementation source
        └── tests
```
