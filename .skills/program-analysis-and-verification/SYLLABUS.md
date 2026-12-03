# Program Analysis and Verification — EL404
3 credits; 15 weeks. Prerequisites: CS203 Programming Languages and CS301 Theory of Computation. This is the learner-approved composite outline, not an official university syllabus.

| Week | Topic | Reference orientation | Practical evidence |
|---|---|---|---|
| 1 | Introduction to Program Analysis | CMU | Classify static/dynamic analyses; identify false positives and negatives |
| 2 | Formal Semantics | MIT | Define small-step rules for a tiny imperative language |
| 3 | Control Flow Graph | CMU | Build CFGs with branches and loops |
| 4 | Data Flow Analysis | CMU | Implement reaching definitions and liveness using a worklist |
| 5 | Alias and Pointer Analysis | CMU | Compute conservative points-to sets |
| 6 | Interprocedural Analysis | CMU | Analyze calls using summaries; compare context sensitivity |
| 7 | Abstract Interpretation | MIT | Implement interval analysis, joins and widening |
| 8 | Type Systems and Type Checking | MIT | Implement typing rules; explain preservation and progress |
| 9 | Symbolic Execution | CMU | Generate path constraints and counterexamples |
| 10 | Hoare Logic | ETH | Derive pre/postconditions and loop invariants |
| 11 | SAT and SMT Solvers | ETH | Encode verification conditions; interpret SAT/UNSAT/UNKNOWN |
| 12 | Model Checking | MIT | Explore finite transition systems and check safety/liveness |
| 13 | Heap and Memory Verification | ETH | Specify ownership, aliasing and heap invariants |
| 14 | Concurrent Program Verification | ETH | Model interleavings, races and deadlock |
| 15 | Final Project | Composite | AI Code Verification Engine |

## Assessment (local study rubric)
Weekly labs 35%, independent quizzes 25%, final project 40%. Each graded task uses a 0–100 rubric with explicit criteria. Do not claim university credit or official grades.

## Project
Build a Python verifier for a documented subset of a language, with CFG/data-flow analysis, symbolic execution, SMT-backed invariant checks, counterexample reports, tests and an integration interface for an AI coding agent. Include unsupported constructs, solver timeouts, bounds, soundness assumptions, reproducible examples and a README. Evaluate on correct and intentionally faulty examples; never equate absence of findings with proof outside the model.

## References
- CMU Program Analysis (17-355): https://coursecatalog.web.cmu.edu/schools-colleges/schoolofcomputerscience/courses/
- MIT Fundamentals of Program Analysis: https://ocw.mit.edu/courses/6-820-fundamentals-of-program-analysis-fall-2015/
- ETH Program Verification: https://www.pm.inf.ethz.ch/education/courses/program-verification.html
- Software Foundations: https://softwarefoundations.cis.upenn.edu/
- Principles of Program Analysis (Nielson, Nielson, Hankin); The Calculus of Computation (Bradley, Manna).
These are reference leads from the prior discussion; exact course coverage and availability must be checked before attributing specific lessons. Do not invent citations or reproduce copyrighted course material.
