# Agent Building Rules

The **project owner** is the person or team authorized to approve scope and releases. The **coordinator** maintains shared records and verifies outcomes. An **executor** works on one assigned ticket in a fresh context. One person can coordinate a project and also do the work.

## BR-01: Project Foundation and Development Tracking

**BR-01–09 apply to all build and development work in every profile and directory.** Apply the relevant rules to the work being done now, including changes to existing projects, prototypes, scripts, tests, reviews and handoffs. Use the current rules at setup, before implementation, at each ticket boundary and on resumption or handoff. Pass the relevant rule text and scope to each fresh executor, not prior ticket chat.

New projects and projects already using BR-01 keep the records below. For other existing projects, use their own records for current work. Do not backfill history or restructure a repository merely to adopt these rules. A standalone task does not need a new project. Preserve existing instructions and permissions; resolve material conflicts before proceeding.

Keep enough context in the project folder for another authorized developer, agent or IDE to understand the project, recover its current state and continue without the original conversation.

### Planning and execution authority

A plan grants no authority by itself.

- **Plan only:** inspect permitted sources read-only, deliver the plan and stop. Answer in chat unless a file is requested. If so, write only the requested plan at the agreed location. A plan request alone does not authorize project setup, implementation, tests, delegation, ticket creation, commits or publication. Separately authorized actions remain permitted.
- **Implementation authorized:** plan as needed and proceed within scope. Finishing a plan is not a new approval gate. Pause for an explicit checkpoint, a material decision that belongs to the user or a safety or permission boundary.

### Project setup: instructions and four project records

For new projects and projects already using these records, create or reuse a short `AGENTS.md` at the project root before implementation. Point to the four records below and the ticket handoff procedure (BR-03). Preserve existing instructions and records.

**Read at handoff; edit only for a lasting change.** Change `AGENTS.md` only when a standing project instruction, essential reference or exceptional design constraint (BR-02) is new, has changed or is wrong. Ask: what would a future contributor get wrong without it? Keep shared rules at their source. Link to detailed procedures and state when they are required.

Keep the current phase, assignments, temporary workarounds and results in the project records, not `AGENTS.md`. One-time approvals stay in their authorized records. A bug or correction alone is not a new instruction: fix the cause first (BR-05, BR-08).

Create or reuse these four Markdown files at the project root at the same time. Fill in what is known and label open questions. Keep decisions, plans, assignments and progress inside the project folder. Use stable, searchable IDs and relative links.

| File | Question it answers | What belongs here |
|---|---|---|
| `GRAND_PLAN.md` | What are we building, why, and in what order? | Intended outcome, scope and exclusions, phases, dependencies, success criteria, and links to relevant features and any detailed plans. |
| `FEATURE_MAP.md` | What can a user or caller do, and where is it implemented? | One entry per capability. Connect the action and expected behavior to the entry point, frontend, backend, data, checks and related tickets, where applicable. Identify planned parts separately from existing ones. |
| `TODO.md` | What work remains, and who owns it? | Open milestones by ticket: link to `TASK.md`, owner or unassigned, status and next step or blocker. No completed rows or history. |
| `TASK.md` | Where are we now, and how did we get here? | A short project index and the permanent record of each ticket and milestone: assignments, material progress, decisions, handoffs, outcomes and verification evidence. |

Update the plan when direction changes. Update the feature map when behavior or implementation changes. Start from a capability, not a directory. For example, **Export filtered orders** connects the Export button, selected filters, export handler, order query and a check that the CSV contains only matching orders. A CLI or API can be the entry point instead of a screen.

When multiple tickets deliver one capability, use `FEATURE_MAP.md` to define the smallest complete user or caller journey: entry point, conditions, observable end and exclusions. Identify the existing ticket and owner responsible for verifying the combined result under BR-04. Link the feature to that evidence in `TASK.md`.

### Connect planning to work

- **Direct:** plan in `GRAND_PLAN.md` or, for small tickets, `TASK.md`. No spec or package needed.
- **Specification-based planning (optional):** link the Grand Plan to the approved specification and tickets. Don’t copy them. This grants no authority to publish or execute.
- **Both:** one reviewed plan and one implementation per development ticket. Include diagnosed in-scope fixes and verification. Log small, checkable milestones once in `TASK.md`; reuse IDs in `TODO.md` for open work. Verify the outcome against acceptance criteria to close.
- Base proposed restrictions on requirements, safety needs, verified limits or real budgets. Honor explicit limits. Never turn estimates or phase counts into approval gates. Advice is optional.

### Keep one record of ownership

`TASK.md` is authoritative for work history and assignments. `TODO.md` shows open work. No separate assignment file.

Start each active milestone with its current state and next step. Link to existing durable records for routine attempts and batch progress. If only those details change, update their source alone. Without a durable source, keep necessary history below the current state in `TASK.md`.

1. At the top of `TASK.md`, show **current phase · last verified result · active milestones by ticket · blockers · next action · relevant features**. Use project-relative links to stable ID-only headings. Keep IDs when titles or owners change.
2. Before parallel work starts, name one coordinator to update the shared records. Record each assignment under its milestone: owner, scope, expected result and dependencies. Split independently owned work into separate milestones. Give overlapping edits one owner or sequence them. Workers return results and evidence to the coordinator.
3. Record material progress, decisions, blockers and ownership changes in `TASK.md` first. In the same update, refresh only affected index entries and `TODO.md` rows. Preserve prior owners and handoff reasons. A worker report alone is not acceptance. Keep blocked and review work visible until resolved.
4. On verification, record the result and evidence, then remove the active row. Completed assignments live only in `TASK.md`. Record cancellation with its reason, not as success. If reopened, restore the row under the same ID and preserve the earlier outcome.
5. When reading `TASK.md`, start at its index. Follow the milestone to its ticket plan and feature. If interrupted updates left the files inconsistent, reconcile against the record and actual work before resuming. Never infer that a process is running from an owner label.

### Example handoff (illustrative)

**Feature F-04 · Export filtered orders → ticket T-12.** The `TASK.md` index links to `T-12-M1` (API verified), `T-12-M2` (the frontend developer owns the UI) and `T-12-M3` (integration blocked on M2). Only M2 and M3 appear under T-12 in `TODO.md`.

`[T-12-M2](TASK.md#t-12-m2) · Frontend developer · in review · confirm selected filters reach the API` points to `### T-12-M2`. Routine checks stay in the linked results. When M2 passes, retain its evidence and owner there, remove its row and mark M3 ready if all dependencies are satisfied.

## BR-02: Comment-Free Code

Do not write explanatory comments in any code, including tests, scripts and examples. Do not use optional docstrings, banners, commented-out code or inline TODOs and FIXMEs as substitutes. Use names, structure, types and tests to make behavior clear. Track unfinished work in `TODO.md`.

Do not transfer unnecessary explanations from code into documentation. Prefer expressing constraints through code, types and tests. Preserve only otherwise-unrecoverable facts that materially affect future engineering decisions, in the most relevant existing project record. Distinguish historical rationale from active requirements. Reserve `AGENTS.md` for essential standing instructions.

Preserve required legal notices, functional tool directives and published API contracts. Before removing an existing explanation, preserve any otherwise-lost constraint in the project record. Do not sweep untouched files. Include this rule in coding and review handoffs. Check added, edited and deleted comments in the diff; fix and recheck violations before acceptance.

## BR-03: Ticket-Level Context Isolation

Each ticket starts in a fresh working context. A ticket, not each step or milestone, is the reset boundary. Use a separate fresh context for unrelated projects as well.

**Before creating a large or sealed working copy,** decide what must survive and keep it with the project or service that owns it. Check how the copy could be retired without weakening isolation. If no supported method exists, avoid the copy when safe or plan to retain it.

**At handoff,** use existing evidence to check dependencies this work introduced or changed. Can the owner use, maintain and recover the result without the temporary folder? A path in a log alone is not a dependency. If a required input exists only there, or its role is unclear, protect it and keep the affected work open. Never move, hide or delete files to check.

1. **Record the actual state before resetting.** Update project records according to BR-01. Close a ticket only after verifying its outcome. If interrupted, preserve current work and keep unfinished work open. Preserve evidence, dependencies, decisions, restrictions and ownership. Keep permission records in their authorized location.
2. **End the departing ticket's working context.** Use a clean context or fresh session for the next ticket. Do not carry over transcripts, compressed recaps, scratch reasoning or old tool output. Compression is not a reset. In parallel work, leave unrelated workers intact. If the current environment cannot provide a clean context, leave the handoff on disk and start the next ticket only in a fresh session. A reset neither deletes history nor grants permission.
3. **Reload the baseline in order.** Read the applicable global harness rules, then the project's `AGENTS.md`, `GRAND_PLAN.md`, `FEATURE_MAP.md`, `TODO.md` and `TASK.md`. Read the `TASK.md` index, current milestone state and relevant evidence, not the full history.
4. **Start only the next authorized ticket.** Now read that ticket's execution plan, whether in `TASK.md` or a linked document. Follow only the relevant specification, code, tests and evidence needed to execute it. Do not preload other ticket plans.
5. **Repair missing context at its source.** If the agent needs an earlier conversation to know what to do, identify the missing fact, decision or link. Verify it from the appropriate source and fix the owning document. If a material decision remains unclear, ask for that decision before proceeding with affected work. Do not solve the gap by importing the previous session.

**Handle rare exceptions manually.** If an interruption, obsolete assignment or scope conflict makes the next action unclear, record the blocker and the one decision needed in `TASK.md`. Ask the project owner before continuing the affected action. Do not silently merge stale work or reuse a spent approval. Continue independent authorized work. Consider automation only if the problem recurs or the consequences warrant it.

**Handoff check:** Can a fresh agent identify the next authorized ticket, find its plan, explain the relevant constraints and determine how to verify success without asking the previous agent what happened?

## BR-04: Ticket and Feature End-to-End Testing

Test the outcome promised by the ticket, from its real entry point to its observable result. The ticket defines its own boundary; the Feature Map defines the combined behavior across tickets. Once the relevant parts are integrated, verify that journey on the final result. Reuse ticket evidence that already proves the complete journey. Passing components alone do not prove the feature. Neither a duplicate test nor a full-project rerun is implied.

### Define the test before implementation

In the existing ticket execution plan, state the target, starting boundary, ending boundary, observable success criteria and exclusions. A single sentence is enough when it is precise:

> Given [starting conditions], when [a user or caller acts through the agreed entry point], then [specific observable result at the endpoint]. Excludes [unrelated behavior].

If the outcome cannot be observed at those boundaries, clarify the ticket, its dependencies or how the work is divided before building. Do not silently narrow the goal to what is easiest to test.

### Test behavior, not implementation

Derive expected results from the requirement, not from the code under test. Assert what the caller can observe: returned values, visible state, external effects or contract-defined errors. Check the error category callers use, not incidental wording. For an exclusion, include a matching case as well as a nonmatching one so returning nothing cannot pass by accident.

Judge a check by two questions: would it fail if the promised behavior broke? Would it still pass after an internal rewrite that preserved the behavior? These are criteria for the existing check, not instructions to build extra test suites.

### Test the workflow, not every part

- Exercise the real path between the agreed boundaries. Use the smallest set of scenarios that demonstrates the promised behavior. An intermediate success, a mock of the behavior under test or a collection of passing component tests cannot substitute for the result.
- Milestones organize implementation. They do not each trigger a separate test suite. Use focused checks only to diagnose a failure, resolve a specific acceptance gap, address a concrete risk or satisfy a mandatory requirement. Retain required safety and regression checks.
- If the path is blocked, record where it stopped. Diagnose there, correct the cause, then verify the original outcome. Do not expand into unrelated work or claim success from a partial test.
- Stop when the agreed outcome is demonstrated, mandatory checks pass and no known blocker remains. Record the observed result and evidence in `TASK.md` before closing under BR-03. Do not rerun valid checks or expand coverage merely for additional confidence.

### Acceptance and evidence

- **Claim only what was demonstrated.** Distinguish implementation, ticket verification, feature verification, acceptance, deployment and verification in the target environment. These are different claims, not six mandatory stages. Keep work open at the level where proof is missing. Apply BR-09 before any release.
- **Keep one durable evidence line in `TASK.md`.** Include the ticket or feature, exact working state or artifact, relevant environment, expected versus observed result and remaining limits. Keep a short sanitized result inside the project. Use a durable authorized reference for proof requiring independent inspection. Label temporary references. Never copy secrets, private records or live approval tokens into project records or worker briefs.
- **Reuse valid evidence.** When code, configuration, inputs or integration change, invalidate only affected claims. Recheck those on the final result, plus mandatory checks. A change to filter serialization can invalidate the export proof; an unrelated documentation edit does not.

### Example · Export filtered orders

For a user-facing export ticket, start with known matching and nonmatching orders. Apply a filter in the UI, select Export and inspect the downloaded CSV. It must contain exactly the matching order IDs. A successful HTTP response alone does not prove that outcome. Creating orders and testing unrelated account flows are outside the boundary.

If a different ticket promises only an export API, the request and the returned CSV are its endpoints. That proves the API contract, not the UI workflow.

Illustrative evidence: `F-04 | candidate 3, staging | expected IDs 12 and 19 only; observed 12 and 19 only | verified in staging; not deployed.`

## BR-05: Evidence-Based Debugging

1. **Establish the failure.** Inspect the strongest available evidence of the reported behavior and its conditions. Reuse reliable observations when they establish the failure. Reproduce or instrument the original path when needed to resolve a material uncertainty. Do not recreate harmful, irreversible or costly effects merely to obtain evidence already available. Distinguish simulations from original observations. If the failure cannot be established, record the gap; do not ship a speculative fix. Back out only your own unsupported changes when safe and authorized.
2. **Eliminate competing explanations.** When several causes fit, choose the lowest-cost observation that best separates them. Check that the observation itself is reliable. Use runtime evidence to eliminate alternatives and confirm the mechanism before changing the implementation.
3. **Find the first wrong decision.** Before choosing a repair, identify the condition that allowed the failure. Is it isolated, or can the same design produce it elsewhere? If the triggering state is valid, fix its handling. If it should never exist, correct what produced it. Do not mask the cause with a guard, retry, clamp or swallowed error. If the causal repair exceeds the ticket, surface the scope decision rather than substituting a workaround.
4. **Check related paths; keep repairs in scope.** Once the cause is confirmed, inspect directly related paths before selecting the repair. Apply BR-07 on the first occurrence. Distinguish a shared cause from independent copies of a defect and from similar code with different intended behavior. Fix confirmed defects only within authorized scope. Record confirmed out-of-scope defects and evidence in `TASK.md` for prioritization, not as authorized work. If one blocks the ticket outcome, flag the dependency and resolve scope before continuing affected work. Do not turn this check into a repository-wide audit or unrelated refactor.
5. **Challenge a repeated premise.** If two fixes sharing an assumption fail the same check, stop. Before another fix, write the assumption in one sentence in the ticket's `TASK.md` entry. Name what would look different if it were false, make that observation and record the result. Revise the explanation if contradicted. This does not authorize a second attempt or relax earlier stop and retry requirements.
6. **Prove the repair.** Verify the corrected behavior through the affected interface under equivalent relevant conditions. If repeating the original action is unsafe, irreversible or unauthorized, use an authorized equivalent that exercises the same failure mechanism. State what it cannot establish and keep unverified outcomes open. Record before/after evidence under BR-04. A build, cached result, agent report or unrelated test cannot establish that the reported bug is fixed.

## BR-06: Data Models and Trust Boundaries

- **Model data first.** Before writing logic, identify the authoritative schema, valid states and main read, write and transformation paths. Choose a representation that fits those paths. Derive types from the schema where available rather than maintaining parallel definitions.
- **Prevent invalid states.** When confusing values could cause a material error, use distinct types or a checked interface that prevents or detects the mix-up. Different meanings alone do not require separate types. Model mutually exclusive states as alternatives and require each state's necessary data. For example, a completed task must carry its completion evidence.
- **Validate at the boundary.** Parse and validate external inputs, including configuration, API payloads, CLI arguments and database rows, as they enter the trusted model. Handle errors there. Avoid repeating the same checks internally while those guarantees hold. Validate again when trust or the relevant guarantees change.

## BR-07: Subtract Before Adding

Before adding a mechanism, ask whether the same required outcome can be achieved by eliminating unnecessary work, reusing existing capabilities or simplifying the design. Compare the ongoing cost of each approach, not just the effort to build it. Preserve user requirements and required safeguards.

Before choosing a repair, ask whether removing an unnecessary path or giving a shared decision one authoritative source would prevent recurrence. Compare that option with a local correction when they differ. Weigh the risk left behind against the risk of changing working behavior, including migration, compatibility, verification and recovery. For comparable risk, prefer the simpler design to operate and maintain. Avoid unrelated edits and speculative abstractions, validators or fallbacks. Stay within the authorized scope and preserve required safeguards.

## BR-08: Enforce Repeatable Decisions in the Codebase

- **Prefer deterministic enforcement.** Where software can reliably decide whether a rule holds, prefer a type, constrained API, formatter, lint rule or existing automated check to repeated prompts. Choose the simplest effective option whose benefit justifies its maintenance cost. Reuse project tooling before adding machinery.
- **Reassess on recurrence.** Do not wait for a second failure to consider prevention. If the same correction is needed twice, reassess why the mistake remains possible. If a proportionate structural fix is available and authorized, implement it at the decision point. Verify it rejects the mistake and permits valid behavior before retiring redundant local guidance. If judgment is essential, retain one concise instruction with a failure example. If enforcement exceeds the ticket, record the proposal instead of expanding scope. Preserve required project records and standing rules.

## BR-09: Release Authority and Recovery

**Acceptance is not permission to release.** A successful test does not authorize deployment, publication, migration, deletion, changes to live systems or material spending. Honor existing permissions exactly. The project owner decides any new rollout or material risk.

- **Ordinary reversible changes:** preserve existing user work and know how to undo only the agent's changes. No formal rollback plan is required for routine edits.
- **Consequential changes:** before acting, identify affected data, systems or consumers, how to detect failure, when to stop, how to restore or safely repair the actual state and how to verify recovery. If recovery is uncertain or impossible, stop for the project owner’s decision before the irreversible step.
- **Uncertain effects:** establish what actually happened before retrying. Never assume a timeout means nothing changed or that the original authorization permits destructive recovery.

Reverting application code does not restore identifiers overwritten by a migration. Establish a viable data recovery or forward-repair path before changing those records.
