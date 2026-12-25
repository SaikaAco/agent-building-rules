# Agent Building Rules

Nine rules for building software with AI coding agents. Keep the project understandable after the chat ends, give each ticket a fresh context, and verify what the user actually gets.

**[Read the complete rulebook](BUILDING_RULES.md)** · [Quick start](#quick-start) · [Example handoff](#example-handoff)

## What should survive a chat reset?

Imagine a new developer opens your repository tomorrow. Can they tell which work is approved, what has been verified, and where to pick up? If the answer lives only in a conversation, the project is missing a record.

The rules put those answers in the project. One coordinator maintains the shared record. A fresh executor gets the current assignment, its constraints, and the evidence needed to finish it. A solo developer can use the same approach across separate sessions.

## Quick start

1. Read [BUILDING_RULES.md](BUILDING_RULES.md) and decide whether the conventions fit your project. In particular, BR-02 is deliberately strict about explanatory code comments.
2. Once adopted, apply the relevant rules to current work across projects, including maintenance, scripts and reviews. Point to one reviewed copy. With the owner's permission, include the following paragraph in `AGENTS.md` or your coding agent’s equivalent project instructions, adjusting the path. Preserve existing guidance. You can also give the paragraph directly to the agent.

   > Read and apply `BUILDING_RULES.md` at setup, before implementation, at ticket boundaries, and when resuming or handing off work. Use the project records to identify the current authorized ticket. Give each executor a fresh context with the applicable rules, scope, and acceptance criteria, without prior ticket chat. Ask the project owner if authority is unclear.

3. **Plan only?** Return the requested plan and stop. **Implementation authorized?** Define the user outcome, how you will check it and what is out of scope. Use the existing tracker for an established project. No history import, repository conversion or project setup for a standalone task. New projects and projects already using BR-01 create or reuse the four records below before implementation.

| File | What to put there |
| --- | --- |
| `GRAND_PLAN.md` | Goal, scope, dependencies, and what counts as success |
| `FEATURE_MAP.md` | The user journey, related tickets, and who checks the combined result |
| `TODO.md` | Open work, owner, next action, and links to the relevant milestones |
| `TASK.md` | A short index, then the history of decisions, assignments, handoffs, and evidence |

Keep `AGENTS.md` for lasting instructions. Record progress in `TASK.md` and open work in `TODO.md`. A routine handoff does not require changing project instructions.

**One plan and one implementation do not mean two messages.** If verification finds a defect within the agreed scope, correct the cause and recheck it in the same ticket. An estimate is not an approval limit. An explicit budget or safety boundary still applies.

No plugin or service is required. These documents guide people and agents; they do not enforce isolation, grant permissions, or run tests.

## The nine rules

| Rule | Question to ask |
| --- | --- |
| [BR-01 · Project records](BUILDING_RULES.md#br-01-project-foundation-and-development-tracking) | Could someone continue using the repository alone? |
| [BR-02 · Comment-free code](BUILDING_RULES.md#br-02-comment-free-code) | Can the code explain itself while the project preserves unusual constraints? |
| [BR-03 · Ticket isolation](BUILDING_RULES.md#br-03-ticket-level-context-isolation) | Does the next executor have the right assignment without the previous conversation? |
| [BR-04 · End-to-end testing](BUILDING_RULES.md#br-04-ticket-and-feature-end-to-end-testing) | Did the user get the promised result? |
| [BR-05 · Debugging](BUILDING_RULES.md#br-05-evidence-based-debugging) | Where did the first wrong decision occur, and what evidence rules out other causes? |
| [BR-06 · Data and trust](BUILDING_RULES.md#br-06-data-models-and-trust-boundaries) | Where does external input become trusted data? |
| [BR-07 · Simplification](BUILDING_RULES.md#br-07-subtract-before-adding) | Can we remove something instead of adding another mechanism? |
| [BR-08 · Repeatable decisions](BUILDING_RULES.md#br-08-enforce-repeatable-decisions-in-the-codebase) | Could a type, test, or existing tool prevent this recurring mistake? |
| [BR-09 · Release authority](BUILDING_RULES.md#br-09-release-authority-and-recovery) | Who can authorize the change, and how would we recover? |

## Example handoff

**Feature:** Export only the orders matching the selected status. The sample data contains two paid orders (`12`, `19`) and one unpaid order (`23`).

- **T-21 — API.** Verify that `GET /export?status=paid` returns a CSV with exactly `12` and `19`. Record the endpoint, fields, and observed result in `TASK.md`.
- **T-22 — UI and integration.** Start a fresh session from the project records. Connect the filter and Export button to the documented endpoint. Do not change the API. This ticket also owns the combined check in `FEATURE_MAP.md`.

A useful handoff to the second executor fits in a few lines:

> The API contract and evidence are in `TASK.md` under T-21. Your scope is T-22 only. Connect the filter and download controls without changing the API. Select **Paid** in the UI, download the CSV, and verify exactly `12` and `19`. Switch to **Unpaid** and verify only `23`. Record observed results and any blocker. Do not deploy.

The second download catches a stale filter. The unpaid row also catches a substring match: `unpaid` contains `paid`. A passing API test alone would miss a button that always sends the previous selection.

## Using or updating the rulebook

The Markdown file is the entire component. Read it directly, or select `development` in the [Hermes Harness Lab starter](https://github.com/SaikaAco/hermes-harness-lab). No Hermes installation is required. Review changes before switching references to a newer revision. To stop using it, withdraw only the reference you added, with permission; keep project history and independent safety requirements.

**Maintainers only:** `BUILDING_RULES.md` is a generated public edition. With Python 3.11+ and an authorized, reviewed source, run from this repository. Replace `OWNER_NAME` with the exact name used in the source’s decision clauses.

```sh
python3 -I -B scripts/render_rules.py path/to/approved-rules.md --owner "OWNER_NAME"
python3 -I -B scripts/render_rules.py path/to/approved-rules.md --owner "OWNER_NAME" --check
```

The first command prints the portable edition for review. The second checks byte equality with the checked-in edition without printing the source. Neither edits files. Older sources with a complete set of matching approval notices still work without `--owner`. Partial notices or conflicting owner names are rejected.

The renderer normalizes headings, roles and examples; it is **not** a general privacy filter. Inspect the source and resulting changes for disclosure and rights before updating the public file. Recheck after edits. Consumers need neither the private source nor the renderer.

## Acknowledgments

The debugging and design rules draw inspiration from Lauren (@poteto)’s writing on debugging, data modeling, and replacing repeated instructions with checks in code.
