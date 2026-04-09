# Architecture

ToolWeaver separates deterministic checks from semantic replanning:

```text
user request
    |
    v
Dynamic Tool Discovery -----> compact candidate tool set
    |
    v
host agent / tool call
    |
    v
trace + execution state
    |
    +--> schema validator -----------+
    |                                |
    +--> failure diagnoser ----------+--> critic / replanner
                                         |
                                         v
                                targeted recovery plan
                                         |
                                         v
                                  bounded retry budget
```

## Why dynamic discovery?

Sending every tool schema to an LLM increases context size and makes similarly named tools compete for attention. The discovery stage retrieves a small candidate set before execution. The base implementation uses deterministic lexical scoring with schema-aware bonuses so it can run offline; the `DynamicToolDiscoverer` interface can be replaced by a dense or hybrid retriever.

## Failure taxonomy

The controlled benchmark contains five classes:

1. tool selection;
2. missing required argument;
3. wrong argument type / schema mismatch;
4. execution error;
5. premature termination.

Schema failures are handled deterministically. Tool-selection and termination failures can be passed to an LLM critic in a production host; this repository keeps the benchmark dependency-free by making the recovery plan deterministic.
