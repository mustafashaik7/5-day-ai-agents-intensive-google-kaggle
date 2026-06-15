# Capstone Architecture

## Initial Architecture

```text
User
  ↓
Agent Orchestrator
  ↓
Planner / Reasoner
  ↓
Tool Router
  ↓
Knowledge Search Tool | Summarization Tool | Memory Tool | Evaluation Tool
  ↓
Response Composer
  ↓
User
```

## Design Notes

- Keep human-in-the-loop review for sensitive workflows.
- Require citations for retrieved knowledge.
- Log inputs, tool calls, observations, and final responses.
- Separate administrative knowledge workflows from clinical use cases.
