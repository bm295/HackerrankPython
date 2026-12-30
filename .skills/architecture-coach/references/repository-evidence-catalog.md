# Checked repository evidence catalog

Initial inspection: 2026-12-25 (Vietnam local date). These are pinned starting points, not a fixed question bank or a ranking of implementation quality. Apply the [Technology Lifecycle Gate](technology-lifecycle.md) before adapting any catalog entry: pinned historical refs are not default current versions, and manifests, supported target versions and version-specific behavior must be revalidated; keep actual upstream version and synthetic baseline distinct. Revalidate relevant source, caller, tests, release and issue/PR status when generating a new question; do not confuse the snapshot with a released version. Tests below were inspected, not run. Ordinary behavior tests are not labeled bug-specific regression tests. The coach must adapt evidence to the selected domain/layer rather than defaulting to commerce.

## DB and backend: reservation, ORM and concurrency

### Saleor (Python / Django, commerce)
- **Implemented:** [warehouse management, allocate_stocks](https://github.com/saleor/saleor/blob/30e96205b5ec2045a8f298aea62f831a296eecfe/saleor/warehouse/management.py#L90-L213). At this ref the operation is wrapped in an atomic transaction, obtains stock rows through a lock helper, accounts for reservations and allocation quantities, raises a business exception for insufficient stock, creates allocation records and updates allocated counters. Inspect the lock helper and all writer paths before asserting broader safety.
- **Tested:** [test_allocate_stock_insufficient_stock_due_to_reservations](https://github.com/saleor/saleor/blob/30e96205b5ec2045a8f298aea62f831a296eecfe/saleor/warehouse/tests/test_stock_management.py#L337-L360) checks that the exception is raised and no allocation exists. This is a business-invariant test, not evidence of a concurrent timing test.
- **Adaptation:** compare row locking with conditional writes and optimistic concurrency for a multi-row allocation operation. Do not imply that identical lock scope or quantity semantics apply to every stock model.

### Medusa (TypeScript / commerce workflows)
- **Implemented:** [reserve-inventory step](https://github.com/medusajs/medusa/blob/611af9c1cb4731ea025bbfd4786d91fc42b49c85/packages/core/core-flows/src/cart/steps/reserve-inventory.ts#L67-L116) resolves inventory and locking services, derives distinct item IDs, wraps reservation creation with locking and similarly protects compensation deletion. [complete-cart workflow](https://github.com/medusajs/medusa/blob/611af9c1cb4731ea025bbfd4786d91fc42b49c85/packages/core/core-flows/src/cart/workflows/complete-cart.ts#L640-L675) calls the reservation step inside a parallel batch. The scope of the workflow lock must not be confused with safety of every direct module caller.
- **Tested:** [inventory-module-service.spec.ts](https://github.com/medusajs/medusa/blob/611af9c1cb4731ea025bbfd4786d91fc42b49c85/packages/modules/inventory/integration-tests/__tests__/inventory-module-service.spec.ts#L147-L208) covers inventory-level validation and combined quantities. Do not claim these tests prove concurrent direct-call safety.
- **Reported (open at inspection):** [issue #16569](https://github.com/medusajs/medusa/issues/16569), direct reservation calls without workflow locking allegedly oversubscribe and diverge from the reservation aggregate in v2.19.0. The reported reproduction is not an independently executed benchmark.
- **Proposed, closed and not merged:** [PR #16575](https://github.com/medusajs/medusa/pull/16575) proposes transaction-scoped inventory-level row locking; [diff](https://github.com/medusajs/medusa/pull/16575/files) includes a concurrent reservation test file. It is not evidence of a currently shipped fix. [Issue #16576](https://github.com/medusajs/medusa/issues/16576) reports lost updates in direct adjustment and was closed as not planned. [Issue #16825](https://github.com/medusajs/medusa/issues/16825) reports orphaned orders on parallel-step failure; linked [PR #16949](https://github.com/medusajs/medusa/pull/16949) was closed without merge. Treat proposed regression tests as proposed, not passing or released tests.
- **Adaptation:** compare per-cart vs shared-inventory coordination, transactional persistence, compensation and replay. Derive a synthetic test for last-unit reservation and aggregate reconciliation; do not assert that all current Medusa flows are affected.

### nopCommerce (C# / commerce)
- **Implemented:** [ProductService.AdjustInventoryAsync](https://github.com/nopSolutions/nopCommerce/blob/306be34e51faad08213265394a6cb6c4ceb75158/src/Libraries/Nop.Services/Catalog/ProductService.cs#L1787-L1825) branches by inventory configuration, calls reservation/unblock operations for multiple warehouses, and in the simple branch mutates stock and calls update/history services. Inspect repository/transaction code before claiming a concurrency guarantee; this is not proof of EF Core usage.
- **Reported (open at inspection):** [issue #8085](https://github.com/nopSolutions/nopCommerce/issues/8085) describes a lost-update/overselling scenario in v4.8.3 and proposes database-side arithmetic. The report is not a merged fix, confirmed root cause in every release, or evidence of a passing regression test. No issue-linked regression test was verified at inspection.
- **Adaptation:** contrast a service-level read-modify-write with safe conditional update, concurrency-token retry, and reservation/audit transaction. Distinguish requested repair from actual current implementation.

### EF Core (.NET / relational ORM)
- **Implemented:** [DbContext.SaveChangesAsync](https://github.com/dotnet/efcore/blob/35e8842891a4c3dbbd5328457031a4e046b4463f/src/EFCore/DbContext.cs#L734-L827) defines async saving and concurrency exception behavior.
- **Tested:** [OptimisticConcurrencyTestBase](https://github.com/dotnet/efcore/blob/35e8842891a4c3dbbd5328457031a4e046b4463f/test/EFCore.Specification.Tests/OptimisticConcurrencyTestBase.cs#L104-L153) contains a store-values/reload test and handling successive conflicts in related entities. It demonstrates provider/framework conflict resolution, not a recommendation to always call ReloadAsync in a business retry.
- **Documented:** [optimistic concurrency](https://learn.microsoft.com/en-us/ef/core/saving/concurrency), [ExecuteUpdate/ExecuteDelete](https://learn.microsoft.com/en-us/ef/core/saving/execute-insert-update-delete). Check applicable version/provider; SQL Server rowversion, change tracking and explicit transaction boundaries have distinct semantics. Atomic conditional SQL and ORM-based implementations are valid alternatives under different requirements.
- **Adaptation:** choose actual service method code, tracked unit of work vs immediate update, exception/result policy, no stale tracked overwrite, and tests that distinguish concurrent modification from invalid business state.

### Spring Data JPA (Java / provider-based ORM)
- **Implemented:** [SimpleJpaRepository.save](https://github.com/spring-projects/spring-data-jpa/blob/f3ddf892d566011d41e012ff85502a5f3be7f2ea/spring-data-jpa/src/main/java/org/springframework/data/jpa/repository/support/SimpleJpaRepository.java#L665-L677) and [lock metadata application](https://github.com/spring-projects/spring-data-jpa/blob/f3ddf892d566011d41e012ff85502a5f3be7f2ea/spring-data-jpa/src/main/java/org/springframework/data/jpa/repository/support/SimpleJpaRepository.java#L1007-L1035). These are repository mechanics rather than an example of a full business transaction.
- **Documented:** [transactionality](https://docs.spring.io/spring-data/jpa/reference/jpa/transactions.html), [locking](https://docs.spring.io/spring-data/jpa/reference/jpa/locking.html); verify the JPA provider, entity version mapping, query/update semantics and supporting tests before using a specific behavior as a question key.
- **Adaptation:** service transaction around multiple persistence operations; contrast optimistic versioning, pessimistic lock metadata, and bulk update with persistence context considerations.

## FE: async request lifecycle

### TanStack Query (TypeScript / React-compatible query core)
- **Implemented:** [query cancellation and state lifecycle](https://github.com/TanStack/query/blob/40991b1632e48d50b43c0016fdf4253bd78bc62e/packages/query-core/src/query.ts#L636-L660); read query function/transport handling before guaranteeing real network abort.
- **Merged:** [PR #10476](https://github.com/TanStack/query/pull/10476) was merged 2026-04-25; [diff](https://github.com/TanStack/query/pull/10476/files) contains both the cancellation reason propagation and test addition. Release inclusion not verified.
- **Regression test at inspected ref:** [infiniteQueryBehavior.test.tsx](https://github.com/TanStack/query/blob/40991b1632e48d50b43c0016fdf4253bd78bc62e/packages/query-core/src/__tests__/infiniteQueryBehavior.test.tsx#L342-L382) aborts between refetched pages, verifies the rejection matches the abort reason and asserts one query call. This is a bug-linked test, not a measured performance result.
- **Adaptation:** compare cancel/ignore stale response, query identity, and observable state. Include a delayed prior fetch and an abort/cancellation failure test where relevant; avoid claiming cancel reverses server writes.

## API: validation and observable contract

### FastAPI (Python / HTTP API)
- **Implemented:** [routing dependency resolution and request validation](https://github.com/fastapi/fastapi/blob/551b3d4a53c4c55c08171acde9086630ae5310d2/fastapi/routing.py#L2488-L2514) raises a request-validation error when dependency resolution reports errors.
- **Tested:** [test_path_int_foobar](https://github.com/fastapi/fastapi/blob/551b3d4a53c4c55c08171acde9086630ae5310d2/tests/test_path.py#L44-L58) asserts HTTP 422 and response detail/location for an invalid integer path parameter. It is a contract test, not proof that all errors map to 422.
- **Adaptation:** distinguish malformed request data, missing resource, domain rejection and concurrency conflict. Use the selected API contract, not one framework's status convention as a universal answer.

## Infrastructure: deployment reconciliation

### Kubernetes (Go / platform infrastructure)
- **Implemented:** [rolling deployment controller](https://github.com/kubernetes/kubernetes/blob/93a0fa4e2f206a88f7ae0923bd9aa761b1fccc33/pkg/controller/deployment/rolling.go#L80-L120) considers max unavailability and not-yet-available new replicas in old-replica scale-down reasoning.
- **Tested:** [reconcileOldReplicaSets test](https://github.com/kubernetes/kubernetes/blob/93a0fa4e2f206a88f7ae0923bd9aa761b1fccc33/pkg/controller/deployment/rolling_test.go#L378-L508) covers old replica reconciliation scenarios. Inspect exact case expectations before deriving a question; unit tests are not evidence of end-to-end rollout success.
- **Adaptation:** reason about maxSurge, maxUnavailable, readiness/available replicas, stalled rollout and rollback. Make the deployment assumptions explicit. Cite version-specific official documentation for configuration details.

## Expand the research pool dynamically

Select the competency/domain/layer first and then find suitable maintained projects for the technology and scenario. The initial entries cover the six layers through separate technical mechanisms, not all ten business domains. For new domains or stacks, resolve and inspect comparable repositories (e.g. PostgreSQL engine, Angular, ASP.NET Core, Django, Spring, OpenTelemetry, Argo CD, or domain-specific applications) before making any concrete claim; these names are discovery candidates, not verified entries. Prefer real unit/integration/E2E assertions and issue-linked patches where relevant. Revalidate sources rather than reusing their examples verbatim.

## Modern .NET persistence survey

See [modern-persistence-practice.md](modern-persistence-practice.md#repository-survey--inspected-2026-12-25-vietnam-date) for pinned fintech, inventory, e-commerce and EF Core framework implementation/test evidence, including direct conditional ExecuteUpdateAsync, Repository/Unit of Work, optimistic concurrency and stored procedure mapping. Distinguish application evidence from framework tests, mocked/sequential tests from real-provider concurrency, and sample projects from production systems.

## Testability and production intrusion survey

See [the testability evidence anchors](testability-practice.md#mentor-only-net-evidence--inspected-2026-12-27-vietnam-date) for pinned current-branch examples from ABP, nopCommerce, Orchard Core, ASP.NET Core and eShop, plus the official FakeTimeProvider guide. These distinguish direct timestamps, representative real-clock tests, existing clocks and deterministic native seams. Test assertions inspected but not executed; not a prevalence survey. Re-check the relevant source for each new exercise.

## Exception handling placement survey

See [pinned exception placement evidence](modern-persistence-practice.md#exception-placement-evidence--inspected-2026-12-29-vietnam-date): Jason Taylor CleanArchitecture, Ardalis CleanArchitecture/Specification, Microsoft eShop, ABP Framework and ASP.NET Core Identity. These source slices distinguish direct propagation, transaction rollback/rethrow, typed infrastructure translation and result mapping. They do not prove adoption rates, the entire pipeline of every repository, or actual duplicate-webhook semantics. No external tests executed; revalidate the applicable source/ref and test assertions before adapting.
