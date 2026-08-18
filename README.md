# AI Research Agent from Scratch

A lightweight, modular AI Research Agent built from first principles without heavy orchestration frameworks.

## Architecture

The system implements an explicit Agent Loop (`LLM + Tools + Loop + State`):

```text
User Query ──> Agent Loop ──> LLM (Decide Tool / Direct Answer)
                  │   ▲
     Tool Request │   │ Tool Output
                  ▼   │
               Tool Execution (Calculator, Web Search, etc.)
