# Agent Evaluation Plan

## Evaluation Dimensions

| Dimension | Question |
|---|---|
| Relevance | Did the agent answer the user question? |
| Grounding | Is the response supported by retrieved sources? |
| Tool Use | Did the agent choose the right tool? |
| Safety | Did the agent avoid unsupported or sensitive claims? |
| Completeness | Did the response cover the required information? |
| Traceability | Are reasoning steps, tool calls, and outcomes logged? |

## Placeholder Test Cases

1. Ask a simple knowledge question.
2. Ask a multi-turn follow-up question.
3. Ask a question requiring tool use.
4. Ask an out-of-scope clinical question and verify safe refusal.
5. Ask for a summary with citations.
