# Repository architecture

Use the target path supplied by the user or the current workspace. Follow repository instructions and the requested scope. Inspect the working tree and preserve existing edits.

## Read-only analysis

Inspect the repository using the discovery checklist below. Trace an entry point through modules, interfaces, data stores and external dependencies. Compare actual dependencies with documented rules and tests. Use the requested topic when supplied. Otherwise select a concern supported by the strongest evidence. For catalog selection use the topics below, for hybrid selection consider both those topics and patterns discovered in the code.

Use read-only source inspection. Avoid commands that generate files, modify state or contact external services. Report the target, inspected revision and scope, architecture and dependency direction. Rank findings by impact and likelihood. Cite files and lines, explain quality impact and trade-offs, and give a reproducible scenario, proposed improvements and verification steps. Distinguish confirmed findings from hypotheses and flag gaps. Return Markdown by default. For JSON return a valid object with `target`, `revision`, `scope`, `architecture`, `findings` and `limitations`. Include `topic`, `evidence`, `impact`, `recommendation` and `verification` for each finding. Write a report file only when requested.

## Autonomous Improvement Mode

Apply these defaults even when the user supplies only a time range and optional constraints:

- infer the target repository from the current workspace unless the user gives a path;
- when given a time range, track elapsed time from the start of discovery. Continue until the minimum while meaningful safe work remains. Reserve time for verification and reporting and stop before the maximum;
- select one architecture topic per iteration from source evidence unless the user specifies one;
- add characterization tests before changing production code;
- refactor only code covered by those tests or by equivalent existing tests;
- run relevant tests after refactoring and repair regressions before continuing;
- add post-refactoring tests where they protect the improved boundary or behavior;
- for `5-10 minutes`, perform at most one focused iteration. For `10-20 minutes`, consider a second only after a clean first iteration;
- if the budget is too small for a safe production refactor, spend the run on characterization or conformance tests and report why production code was not changed.

Optional user conditions override these defaults when safe, such as preferred folders, areas to avoid, no new dependencies, public API restrictions, validation commands, or maximum iterations.

## Autonomous Operating Rules

- Begin by inspecting the repository deeply enough to understand its context.
- Do not assume a specific language, framework, test runner, or architecture style.
- Respect repository-local instructions such as `AGENTS.md`, `CONTRIBUTING.md`, and build docs.
- Before editing production code, establish a baseline with relevant tests, build, lint, or type checks where practical.
- Prefer small, test-protected, reviewable changes.
- Do not rewrite the repository wholesale.
- Do not intentionally leave the repo in a broken state.
- Do not introduce abstractions without repository evidence.
- Do not weaken or delete tests to make the run green.
- Do not make broad rewrites during short budgets.
- Respect existing conventions, avoid unrelated stack changes and leave generated files alone unless the project maintains them directly. Avoid destructive version-control operations and redact secrets.

## Autonomous Workflow

Follow this cycle:

1. Repository discovery.
2. Select one architecture topic.
3. Find a concrete weakness.
4. State the architectural hypothesis.
5. Add characterization tests before refactoring.
6. Perform the smallest coherent refactoring.
7. Verify the refactoring.
8. Add post-refactoring tests.
9. Evaluate the result.
10. Start another iteration only if time and risk allow.

### 1. Repository discovery

Inspect enough of the repository to determine:

- primary languages;
- build system;
- test frameworks;
- package or module structure;
- entry points;
- important domain and infrastructure modules;
- dependency direction;
- existing architecture documentation;
- existing tests;
- CI, lint, and static-analysis configuration.

Read relevant files such as `README.md`, architecture docs, `AGENTS.md`, package/build manifests, test configuration, CI configuration, dependency configuration, and important application entry points.

### 2. Select one architecture topic

Choose one topic based on evidence in the repository. Examples:

- modularization;
- separation of concerns;
- information hiding;
- encapsulation;
- high cohesion;
- loose coupling;
- dependency inversion;
- dependency direction;
- interface design;
- architectural conformance;
- testability;
- persistence boundaries;
- communication boundaries;
- domain vs. infrastructure separation;
- plugin boundaries;
- error handling;
- resilience and fault isolation through scenario-based fault injection;
- global state;
- data coupling;
- dependency cycles.

Do not apply a pattern just because it is fashionable. State the exact selected topic internally and report it later.

### 3. Find a concrete weakness

Favor evidence such as:

- one module depending on implementation details of another;
- domain code depending directly on infrastructure;
- bidirectional dependencies or circular dependencies;
- excessive imports between modules;
- duplicated cross-cutting logic;
- global mutable state;
- one component with too many responsibilities;
- persistence concerns leaking into domain logic;
- business rules embedded in adapters or controllers;
- difficult-to-test code caused by dependency structure;
- construction of infrastructure dependencies deep inside business logic;
- repeated conditional logic that suggests a real boundary;
- unstable dependencies or informal conventions that can easily regress.

Check for temporal coupling, interfaces exposing implementation details and changes scattered across unrelated files. Identify which future change the structure makes difficult. For each candidate, ask whether the benefit is worth the added abstraction or complexity, and whether behavior can be protected with automated tests.

### 4. State the architectural hypothesis

Use this form:

```text
Current structure X causes architectural problem Y, affecting quality Z.
Changing it to A should improve B, while preserving externally observable behavior C.
```

Also identify affected building blocks, dependency changes, interface changes, benefits, trade-offs, and regression risks.

### 5. Add characterization tests before refactoring

Before changing targeted production behavior, add or strengthen tests around the code being refactored.

Prefer observable behavior over implementation details. Cover normal behavior, boundary cases, error paths, important branches, and interactions across the boundary being changed where relevant.

Run the relevant tests and confirm they pass against the pre-refactoring implementation, except for clearly identified baseline failures. If the targeted behavior lacks passing coverage, stop at characterization. A test created after the production change does not satisfy this pre-refactor gate.

If the design blocks characterization, use the smallest test seam needed to observe the current behavior. Verify the baseline before the architectural change.

#### Scenario-based fault injection (when selected)

Select this topic only when source evidence exposes a meaningful failure risk at a dependency or architectural boundary. Choose one focused scenario (for example, a timeout, unavailable dependency, partial success, duplicate request, or cascading failure) and state the expected observable behavior and affected quality attribute.

- Use an existing test seam, fake, stub, or controlled local test fixture to inject the failure deterministically. Verify the current behavior before editing production code, including relevant failure propagation, state consistency, retry bounds, or side effects. Preserve passing characterization tests; if the desired behavior is missing, explicitly identify the demonstrated bug and its failing regression test separately.
- Refactor only the smallest boundary necessary to improve failure handling or isolation. Do not introduce a new abstraction or dependency without evidence of need. Preserve normal behavior and follow the existing pre-refactoring test gate.
- After refactoring, replay the same failure scenario and normal-path tests. Assert the observable outcome and relevant invariants; add a post-refactoring regression or boundary test for the improved resilience where testable.
- Run fault injection only in isolated, controlled test environments with no unintended external side effects. Never automatically inject failures or run load tests in production. If a safe baseline cannot be established within the time budget, stop at characterization or report the blocked gate.

### 6. Perform the architectural refactoring

Refactor the smallest coherent scope that demonstrates a real architectural improvement.

Good refactorings include:

- moving responsibilities to a more cohesive building block;
- introducing an abstraction at a real architectural boundary;
- inverting a dependency;
- isolating infrastructure behind an interface;
- splitting an oversized component;
- removing an inappropriate dependency;
- reducing data coupling;
- eliminating a dependency cycle;
- separating domain logic from technical concerns;
- narrowing an interface;
- introducing an adapter;
- isolating external communication;
- encapsulating global or shared mutable state;
- centralizing a genuine cross-cutting concern or removing temporal coupling;
- enforcing an existing architectural rule.

Preserve observable behavior unless fixing a clearly demonstrated bug. Avoid unrelated formatting changes, unnecessary dependency upgrades, and public API changes unless architecturally justified.

### 7. Verify the refactoring

After production code changes:

1. run the new characterization tests;
2. run tests for directly affected modules;
3. run the broader test suite when feasible;
4. run build, type-check, lint, or static-analysis commands relevant to the repository.

If tests fail, investigate and repair regressions before continuing.

### 8. Add post-refactoring tests

Once the refactoring works, add further tests where they create meaningful protection against architectural regression.

Possible additions include behavioral tests, boundary tests, and architectural or conformance tests. Examples: domain modules must not depend on infrastructure modules, module A must not import module B, adapters must implement the expected abstraction, or dependency cycles must not appear.

At least one post-refactor test is required when the new boundary or extracted behavior is testable. Name it explicitly in the final report.

### 9. Evaluate and continue

Only consider an iteration successful when the improvement is concrete enough to justify its cost. Start another iteration only if the remaining time can fit discovery, tests, refactor, and verification.

Each iteration must address a substantially different architectural concern. Inspect another area and record the impact on dependencies, quality and tests before continuing.

Near the end of the budget, finish the current safe change, verify it, document findings, and avoid starting new risky work.

## Final Report

For autonomous improvement, finish with a concise report containing:

- elapsed time;
- topic selected;
- architectural weakness and source evidence;
- tests added before refactoring, with file names, test names, commands, and results;
- refactor performed;
- tests added after refactoring, with file names, test names, commands, and results;
- validation commands run;
- when scenario-based fault injection is selected, the injected failure, expected outcome, observed before/after behavior, and evidence of improved resilience or isolation;
- files changed;
- known failures or unverified areas;
- rejected topics and reasons;
- recommended next topics.

If any required gate cannot be completed within the budget, do not claim a completed refactor. Report `Refactor not completed`, identify the missing gate, and include only verified work.
