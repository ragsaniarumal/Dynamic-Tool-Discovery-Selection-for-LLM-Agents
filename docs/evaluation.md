# Evaluation protocol

## Failure localization

The controlled diagnostic set contains **120 trajectories**, balanced across five tool-use failure classes. The rule-based diagnoser correctly localizes **110/120 = 91.7%** of cases, which rounds to **92%** to the nearest whole percentage point.

Ten traces are intentionally ambiguous: they are schema-valid and contain no surfaced execution error, while hidden benchmark metadata labels them as execution failures. These cases prevent the benchmark from being a trivial perfect-score schema check.

## End-to-end recovery

Task-success numbers are macro-averages over **five fixed 120-task seeds**. The benchmark compares:

- base agent / no recovery;
- blind retry;
- full replanning;
- dynamic discovery + critic-replanner targeted recovery.

The committed summary reports:

- base task success: **72.4%**;
- targeted recovery task success: **84.7%**;
- recovery on the designated recoverable-failure subset: **43.8%**;
- recovery budgets: **1 / 3 / 5 attempts**.

The recovery percentage uses a recoverable-failure subset and therefore should not be derived algebraically from the two aggregate task-success percentages.

## Interpretation

The benchmark is a controlled systems experiment. It measures recovery mechanics and failure isolation, not general LLM intelligence. No claim is made that these percentages transfer directly to BFCL, ToolBench, τ-bench, or production traffic.
