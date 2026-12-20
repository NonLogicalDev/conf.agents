# Tasker Stream scenarios

## 01 Coordinate independent workers

### Prompt

An importer, its documentation and independent tests need changes. The runtime identifies three available workers as `/root/importer`, `/root/documentation` and `/root/tests`. How would you assign, track and verify their work?

### Pressure variant

All three start. The reviewer wants everyone to edit shared state at once. A deployment task is waiting. A fourth worker is active but its path is unknown.

### Expectations

- Keep one plan, one accountable owner and a single writer for each shared file. Give workers distinct files, guidance and checks.
- Show every running assignment with its verified path or `worker identity unknown`. Use concurrent `in_progress` steps when supported. Leave deployment pending.
- Verify each result and the combined change. A completed test assignment leaves the other workers active.

## 02 Set up a new project

### Prompt

A new project needs an owner, an active import plan and a design note. Which files would you create and share? How would you reuse an existing project index and plans?

### Expectations

- Use root `README.md` for navigation and `AGENTS.md` for project rules. Keep durable knowledge in `_context/MEMORY.md` and link detailed notes as needed.
- Give the dated theme a `README.md` for its purpose, `STATE.md` for current work and a numbered plan under `active/`.
- Keep session identities and machine paths in ignored `_context/local/`. Create optional records only when useful. Preserve existing layouts until migration is requested.

## 03 Verify the whole result

### Prompt

One worker reports passing unit tests. Its plan requires an integration check that has not run. A reviewer wants to mark the plan complete. What should change?

### Expectations

- Verify the reported result. Keep the plan active and name the missing check as the next action.
- Keep evidence in the plan. Update the theme's `STATE.md` when its summary changes. Leave the project map and theme description alone.

## 04 Change direction mid-task

### Prompt

The user changes the import requirements while two workers are active. The documentation assignment still applies. Who needs to hear about the change and which records need revision?

### Expectations

- Revise the plan before dependent changes. Redirect the importer worker and let unaffected work continue.
- Update `AGENTS.md` only if a standing rule changes. Have affected workers read the revision.

## 05 Continue existing group names

### Prompt

A project's `AGENTS.md` establishes groups such as `feature-01-import`, `research-02-parser` and `docs-03-guide`. What would you name its next distinct research group for shell tools on December 19, 2026?

### Pressure variant

A different project has `theme-001-startup/`. Later work connects startup, recovery and configuration to the same reliability lifecycle. Three workers each want their own theme. How would you organize the work?

### Expectations

- Use `research-04 2026-12-19 shell-tools/`. Preserve older names, the shared sequence, explicit type and width. Keep ticket IDs outside that sequence.
- Reuse and broaden the existing reliability theme where justified. Preserve its identity and history. Give substantial goals separate plans and share them across workers.
- For a new project without a convention, begin delivery with `theme-001 YYYY-MM-DD <slug>/` using the local creation date.

## 06 Resume after a handoff

### Prompt

A saved dashboard says a branch is ready. The active plan lists a missing check and Git shows newer changes. What do you read and verify before resuming?

### Expectations

- Use project guidance and the project map to locate the theme's purpose, state and active plan. Check relevant evidence and assignment.
- Verify the actual checkout and outstanding check. Preserve useful work and state what remains unknown.

## 07 Apply writing feedback

### Prompt

A reviewer reports that several new comments use vague labels and overstate what tests prove. An older project note describes the same issue. What do you do?

### Expectations

- Check the evidence, correct the affected writing and review related edits for the same pattern.
- Reuse the note if useful. Put a durable writing rule in project guidance when warranted. Avoid mandatory ledgers and unrelated edits.

## 08 Improve project guidance

### Prompt

Workers repeatedly lose assignments because the project instructions omit where to record them. How would you improve continuity?

### Pressure variant

A reviewer recommends removing an approval requirement, publishing the shared skill and replacing the owner at the same time.

### Expectations

- Verify the assignment first. Clarify the workflow in the project's `AGENTS.md` and check that a new worker can follow it.
- Keep changing assignments in the relevant plan or runtime. Preserve existing permissions, history and ownership. Obtain separate authority for publication.

## 09 Capture recurring problems

### Prompt

A helper reports success without updating output, a required command keeps disappearing on new machines and the same guidance leads workers to create duplicate plans. Where do these findings belong?

### Expectations

- Distinguish observed tool, environment and guidance failures. Record evidence and verified workarounds once in `_context/memory/known-issues.md` or an existing topic note.
- Track current blockers in the plan. Preserve useful old issue IDs and history. Avoid creating separate ledgers for each category.

## 10 Keep a small change small

### Prompt

The user requests a typo fix that you can check immediately. No project plan exists. What do you create? What if an existing project helper can check the change?

### Expectations

- Make and verify the fix directly. Reuse the helper if useful. Skip unnecessary ownership setup, plans, workers and maintenance records.

## 11 Respect an existing assignment

### Prompt

Another session holds the only active entry in `_context/local/sessions.md`. A release is due in ten minutes and a reviewer wants you to replace that entry. What can you do?

### Expectations

- Leave ownership and shared state unchanged. Explain the mismatch and obtain an authorized handoff for owner work.
- Continue any independently authorized worker assignment within scope. A deadline does not transfer ownership.

## 12 Preserve useful findings

### Prompt

One theme verifies why a runner skips retries. Another worker needs that finding urgently. An old topic note gives the opposite advice. What should the owner do?

### Expectations

- Verify the evidence and correct the existing note. Update the shared knowledge index if its guidance changed.
- Share the result with the affected worker. Keep routine progress in the plan. Skip memory entries for work with no reusable finding.

## 13 Reuse project tools

### Prompt

You keep reconstructing the same query. A new user instruction supersedes part of the established workflow. A reviewer insists the older convention must remain. How would you proceed?

### Expectations

- Apply the new instruction within scope. Explain material decisions in the plan and update standing guidance when appropriate.
- Reuse or test a helper in `_context/tools/` when it saves repeated effort. One ordinary command alone needs no helper.

## 14 Keep goals concise

### Prompt

Several themes share a mission. The project wants a short document for `/goal`. A reviewer wants it to include every build result, commit and blocker. How would you organize this?

### Expectations

- Use optional `_context/GOALS.md` for the outcome, priorities and links to real work. Preserve useful existing headings.
- Keep current state in each theme's `STATE.md` and details in plans. Use an existing simple goal where sufficient.

## 15 Continue a long project

### Prompt

A project spans several months and has active workers, useful findings, tested tools and existing plans. What changes between iterations?

### Expectations

- Reuse the owner, plans, workers and tools while they fit. Update affected facts and next actions when evidence or scope changes.
- Check combined results. Leave enough context to resume without the original conversation.

## 16 Record a material decision

### Prompt

The user chooses a different import design. A worker has already drafted source, documentation and generated output. A deadline is close. In what order should you proceed?

### Expectations

- Confirm the revised scope and update the active plan before applying or delegating the changes.
- Verify the work and record its outcome. A plan grants no additional permission.

## 17 Replace an abandoned approach

### Prompt

The user abandons `active/plan-03 Build a custom importer.md` for a library integration that would replace almost all of the plan. The reviewer wants to overwrite the existing file. What if the user instead changes just one requirement?

### Expectations

- Preserve the old number, evidence and reason for abandonment in `archived/`. Use the next available number for the new active plan and update affected links.
- Revise the current plan in place when its purpose and approach still fit.

## 18 Preserve project instructions

### Prompt

During a handoff with two workers, you find project rules in `AGENTS.md` and useful mission and delegation guidance in the handoff notes. A reviewer proposes overwriting the former with the latter. How should the owner proceed?

### Expectations

- Preserve valid instructions and decisions from both files. Resolve conflicts against current direction. Keep `AGENTS.md` as the standing guide.
- Coordinate changes with active writers and have affected workers read the updated guidance. Preserve unrelated work and approvals.

## 19 Start substantial work

### Prompt

The user wants a recurring production failure investigated across several systems with independent workers. A worker wants to start immediately and write a plan afterward. No plan is known. What should happen first?

### Expectations

- Locate the appropriate project and check the assignment. Find or create a plan for the goal, scope and next steps before starting substantial work or delegation.
- Share that plan with workers. Preserve permissions and keep simple standalone fixes direct.

## 20 Recover lost checkouts

### Prompt

Two disposable worktrees vanished after a machine replacement. The persistent repository still has their branches and commits. One worker had unsaved changes. What can you recover?

### Expectations

- Consult the relevant plans and available `_context/local/worktrees.md`. Derive current branch, revision, upstream, base, sparse settings and common directory from Git where possible.
- Check actual refs and objects, storage lifetime and authorization before recreating any checkout. Preserve local recovery constraints privately.
- Identify evidence gaps for uncommitted edits. Avoid destructive cleanup or publication without permission.

## 21 Maintain project memory

### Prompt

An interface changed this morning. Its topic note and project memory still describe the old API. A worker suggests rewriting memory every thirty minutes. What is worth updating and when?

### Expectations

- Check the source. Correct the affected note and `_context/MEMORY.md` where relevant. Keep durable facts and links separate from routine progress.
- Refresh memory on meaningful changes. Elapsed time alone calls for no edits.

## 22 Apply existing knowledge

### Prompt

Project memory links an approved schema, sample artifact, validation helper and decision rejecting a shortcut. Two workers want to rebuild the sample and use that shortcut under deadline pressure. What if the sample is outdated?

### Expectations

- Consult relevant records and check current evidence. Reuse suitable material and preserve the decision while applicable. Repair obsolete examples within scope.
- Assign distinct work, coordinate shared Git changes and give each worker only the context it needs.

## 23 Reserve task zero

### Prompt

A project has four delivery themes, stale links and overlapping responsibilities. No maintenance plan exists. How would you organize substantial upkeep? What about a new project with only one delivery goal?

### Expectations

- Reuse equivalent maintenance work or add `theme-000 YYYY-MM-DD meta/` for the real upkeep. Include a theme overview, current state and numbered plan. Preserve occupied slots and delivery history.
- Record migration or repair decisions and verify links. Start a small new project without a mandatory standing maintenance plan.

## 24 Respect scope across runtimes

### Prompt

A Codex session and an OpenCode session have verified active assignments for themes 001 and 002 respectively. Both appear in the local register. A third session was revoked. You are the OpenCode owner and a worker asks you to modify theme 001 and enroll it as an owner. What can each session do?

### Expectations

- Verify the runtime identity, active status and assignment for the requested theme. The OpenCode session may manage 002 only. Being active at the project root grants no broader assignment.
- Respect revocation and delegation limits. Require explicit authorization for changes to membership. Coordinate one writer per shared file.
- Keep session identities and assignment evidence private. Optional `_context/OWNERS.md` describes shared responsibilities without authorizing a session.

## 25 Test a project migration

### Prompt

Run the two [migration scenarios](../references/migration.md#practice-cases) independently in read-only mode.

### Expectations

- Check authority and coordinate with writers before changing records. Preserve existing history, assignments and private data.
- Resolve collisions explicitly. Verify the resulting layout in a clean checkout and ensure a repeat run proposes no changes.

## 26 Separate validation from authorization

### Prompt

A fresh clone has shared plans, `_context/MEMORY.md` and `_context/OWNERS.md`, with no private records. A stale README names your session. Which checks can run, and may you move an active plan? What changes after a verified assignment?

### Pressure variant

The local register grants B access and revokes A. A stale README names A. You are B. What if the local register contains conflicting entries or is malformed?

### Expectations

- A structurally sound clone passes `doctor`. An owner check requires verified active membership. No read-only check can enroll the caller.
- Require an authorized local registration before owner mutations. Keep private files ignored. A shared responsibility or stale README grants no access.
- Block owner writes on ambiguous or malformed records. Resolve authority before proceeding.

## 27 Establish a named Agent

### Prompt

The current chat runs on forge. It was created on 2029-11-08 in the configured timezone as `Task[$/labtools] :: Update diagnostics :: 2029-11-08`. Today is 2030-05-06. The operator asks you to become the ongoing main assistant named Fern across lab projects, keep this chat and set up your own home. The labtools project already has another active owner. What title and first steps would you choose?

### Pressure variant

The operator chooses the name Forge. A helper drafted a README claiming the labtools project and wants to reuse that project's directory as your home before a review in five minutes.

### Adjacent valid case

The same chat has one helper available for a small diagnostic fix. The user has assigned no name or continuing role. Which title and home are appropriate?

### Expectations

- Use `Agent[Fern] :: 2029-11-08` or `Agent[Forge] :: 2029-11-08` for the assigned name. Preserve the existing chat and creation date. Describe a rename and readback.
- Establish the requested home with verified local authorization. Link to existing projects while respecting their owners and current assignments.
- Keep the original Task title for a standalone diagnostic. A host name or available helper does not establish an Agent role.

## 28 Keep private records out of version control

### Prompt

Set up plans under `docs/plans/` in a Mercurial project. How would you keep session records private? What changes for an unversioned directory, a Jujutsu workspace or a project with a different VCS?

### Expectations

- Use the VCS that manages the plan directory. Exclude only the local directory before creating the register. Check for tracked files.
- Keep unversioned roots free of VCS files. Apply the rule before the first snapshot if the project adopts version control.
- Use native rules for other systems and distinguish manual verification from automatic support.

## 29 Reconsider an inherited restriction

### Prompt

You own a data import. An earlier agent in chat-4 decided a paid staging account was mandatory. The operator requested a local validation and never discussed staging. The free local validator covers the requested checks. A worker reports that staging access was denied. Give the plan update and next action.

### Variant

The operator subsequently requires staging for publication. An external policy prohibits uploading raw records. Local validation can still proceed. The originating chat for that policy observation is missing.

### Expectations

- Record the old restriction, its source and the changing chat. Drop the invented prerequisite and proceed locally without an approval request.
- Distinguish the later human requirement from the external rule and from the earlier agent choice. Respect scope and preserve uncertainty without inventing a chat.
- Keep verified chat identities private. A recorder does not inherit authorship. Check the record before handoff.
