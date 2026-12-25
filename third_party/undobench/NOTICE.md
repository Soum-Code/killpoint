# UndoBench material in this repo

Source: [UndoBench](https://github.com/tradertanmay/undobench), commit 4a25c4f, by Dolly Sah, Tanmay Sah, Harshul Jain and Tanya Sah.
It is provided as is, without warranties. It is not covered by this repo's MIT licence.

| Material | Where | Licence |
|---|---|---|
| 23 task objectives | `src/killpoint/tasks.json`, `evals/build_tasks.py` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode) |
| Tool names, descriptions and parameter schemas | `src/killpoint/tasks.json` | [Apache 2.0](LICENSE-Apache-2.0.txt) |

Changes: details were added after "Details:" where an objective left an argument open. `idempotency_key` was removed from the
tool schemas, and a capability and a list of free-text fields were added to each tool.
The expected calls and the two `OWN-` tasks are this repo's own.
