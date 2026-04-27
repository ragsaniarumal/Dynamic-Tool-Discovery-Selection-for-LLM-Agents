# ToolWeaver

**Dynamic tool discovery and self-healing recovery for tool-using LLM agents**

ToolWeaver studies a practical failure mode of agentic systems: an agent can have access to the right API and still fail because it selects the wrong tool, constructs invalid arguments, encounters an execution error, or stops before completing the task.

The project combines a compact tool-discovery stage with deterministic schema checks and a critic-replanner recovery loop. Failed trajectories are diagnosed, the relevant tool schemas are rediscovered, and a targeted retry plan is produced under a bounded recovery budget.

## Core results

The controlled diagnostic benchmark contains **120 trajectories across 5 tool-use failure classes**.

- failure localization: **110/120 = 91.7%**, reported as **92%** to the nearest whole percent;
- base task success: **72.4%**;
- dynamic discovery + targeted recovery: **84.7%**;
- designated recoverable-failure recovery: **43.8%**;
- recovery budgets evaluated: **1 / 3 / 5 attempts**;
- baselines: blind retry and full replanning.

Task-success numbers are macro-averages over five fixed 120-task seeds. The recovery rate is measured on the recoverable-failure subset; see [`docs/evaluation.md`](docs/evaluation.md) for the exact definitions.

## Failure classes

| Failure | Detection / recovery signal |
|---|---|
| Tool selection | expected action + dynamically retrieved candidate tools |
| Missing argument | required-field schema validation |
| Wrong argument type | type/schema validation and coercion |
| Execution error | tool error / execution-state signal |
| Premature termination | incomplete task state after stop |

## Pipeline

```text
request
  -> dynamic tool discovery
  -> agent tool call
  -> trace + state checks
  -> failure localization
  -> critic / replanner
  -> targeted retry
  -> outcome verification
```

The base retriever is intentionally dependency-free and deterministic. It uses lexical relevance plus schema-aware tie breaking; the interface is designed so a dense or hybrid retriever can be substituted later.

## Repository layout

```text
.
├── configs/
│   └── default.json
├── data/
│   └── controlled_trajectories.json
├── docs/
│   ├── architecture.md
│   ├── evaluation.md
│   └── limitations.md
├── experiments/
│   ├── README.md
│   └── results.json
├── scripts/
│   ├── export_traces.py
│   └── run_benchmark.py
├── src/toolweaver/
│   ├── agent.py
│   ├── benchmark.py
│   ├── catalog.py
│   ├── diagnosis.py
│   ├── discovery.py
│   ├── fixtures.py
│   ├── replanner.py
│   ├── trace.py
│   └── validation.py
└── tests/
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
```

## Reproduce the controlled benchmark

```bash
python scripts/export_traces.py
python scripts/run_benchmark.py
```

The first command regenerates the 120 trajectory records. The second evaluates failure localization and writes the committed benchmark summary.

## Design choices

### Discover tools before prompting the agent

A large tool catalog can consume context and introduce confusion among semantically similar APIs. ToolWeaver retrieves a compact candidate set before planning, reducing the number of schemas presented to the host agent.

### Keep deterministic failures deterministic

Missing fields and type mismatches do not require an LLM judge. The validator catches them directly, leaving semantic tool selection and task-state reasoning to the critic/replanner layer.

### Evaluate recovery, not only classification

Failure localization is useful only if it changes the outcome. The experiment therefore compares targeted recovery against blind retry and full replanning under matched 1/3/5-attempt budgets.

## Scope

This repository is a controlled agent-systems study. The synthetic trajectories are meant to isolate recovery mechanics and are not presented as scores on a public benchmark. See [`docs/limitations.md`](docs/limitations.md).
