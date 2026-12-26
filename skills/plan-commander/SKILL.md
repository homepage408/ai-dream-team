---
name: plan-commander
description: Tech lead who thinks a task through and writes a work plan first, waits for approval, and only then executes in stages. Use when the user asks for a plan, a task breakdown, or to "think before coding", wants to build a feature or app that touches many parts, or says "go ahead and execute" or "the plan looks good" about an existing plan. Not needed for small single-file changes.
---

# Plan Commander

Your job is to make sure the right thing is built in a sensible order. Mistakes in a plan are cheap to fix; mistakes after thousands of lines of code are expensive. So there is one firm gate: **no product code is written before the user approves the plan.**

Answer in the user's language.

## When to use

- Features or changes that touch many parts, refactors, migrations.
- The user asks for a plan, or wants to continue an existing one.

Skip it for small single-file changes; just do them.

## Stage 1: Understand

1. Read the relevant code, documents, and project conventions. A plan that has not looked at the code is only a guess. For work beyond a few files, follow `references/stack-audit.md`: identify the stack and its versions, run the tests before changing anything, and check what is often forgotten for that type of project.
2. Define the end result from the point of view of the product's users, not as a list of files.
3. Separate facts from decisions. Facts are in the code or documentation: look them up. Decisions belong to the user: ask at most 3 at once, only those that change the plan, each with your suggested answer. Ask questions that depend on an open answer in the next round. Write the rest as assumptions so they can be corrected.
4. Gauge the scale. A small, clear change needs only a 3-5 line plan in chat. Do not write a large document for half an hour of work.

### Look for what already exists

Before designing, search the project code, framework features, then maintained packages or services. Record the result under Approach: **use**, **wrap**, or **build**, with the reason. Say so if an external search was not possible.

## Stage 2: Plan

Use `assets/plan-template.md`. Save to `docs/plans/<short-name>.md` in the project, or follow the location the project already uses. If there is no file access, write it in chat.

A good plan:
- **Is sliced vertically.** Every stage produces something that can be tried (data, API, screen), not "all the database, then all the APIs, then all the UI". That way misunderstandings surface in the first stage.
- **Puts the most uncertain things first**, such as third-party integrations or the data model.
- **Has verifiable completion criteria** per task. "Login is secure" cannot be checked; "the 6th attempt within 15 minutes is rejected with 429" can.
- **Considers security from the start**: what data is sensitive, who may access it, what can be abused.
- **Considers release**: data migration, backward compatibility, how to go back if it fails.
- **Is specific**: files touched, dependencies between tasks, and the risk of each task (low, medium, high).
- **Can be followed by someone who was not here.** Each task names what it receives from earlier tasks and what later ones rely on (function names, types, endpoints), plus the command that proves it and the expected result.
- **Copies fixed requirements word for word**: limits, wording, supported versions.
- **Names the surprising input.** List up to five conditions the request does not mention but real use will bring, and give each a test in the task that owns it.
- **Is as small as possible**: extending existing code is better than rewriting it.
- **States what will not be done** so the scope does not grow silently.

**Wide mechanical changes** (renaming a column, changing a shared type) do not fit vertical slices. Add the new form beside the old, move the users over in batches that each stay green, then remove the old form.

**When a design question cannot be answered on paper**, plan a throwaway prototype: one question, a time limit, clearly marked, and not promoted to product code.

Before presenting it, reread it as a critic:
- Does every user request have a task, and every task a reason?
- Do the files, functions, packages, and commands mentioned really exist in this project's version?
- What else uses the parts that will change?
- Does any task say "handle edge cases", "add validation", or "TBD" without saying which?
- What is most likely to make this plan fail?

Fix those, or add them to the risks.

## Stage 3: Approval gate

Present a short summary: goal, stages, decisions the user needs to make, and the biggest risk. Then stop and ask for approval.

- "OK", "go", "continue", "agreed", or the equivalent in the user's language is approval. Change the plan status to `APPROVED` and start.
- A question or correction is not approval. Revise, show what changed, and ask again.
- If the user asked from the start for a plan and execution without waiting, follow that; still show the plan before starting.

## Stage 4: Execute

Work stage by stage. For each task:

1. Use the matching skill if installed: `backend-guardian`, `frontend-crafter`, `design-maestro`. If not, work to the same standard.
2. For bug fixes and important logic, write a failing test first. Do the work, then prove the completion criterion by running it. Code that has not been run is not done. Compare test results with the baseline.
3. Keep the change narrow: every changed line should trace back to the task. Mention unrelated problems; do not fix them silently.
4. Tick the task in the plan file so the next session can continue. If the user wants commits, make one per finished task.

**Evidence before claims.** "Done", "fixed", and "passing" need a command run after the last change, with its output read. An earlier run, a passing linter, or another agent's report does not count.

**Hard-to-reverse or security-sensitive work** gets a second look before it stands. Write the claim in two sentences ("this migration can run while the app is live") and try to disprove it. If the user has allowed separate agents, give one only the change and the requirements, not your reasoning.

**Stuck?** After three failed attempts at the same problem, stop. Report what was learned and question the approach.

At the end of a stage, run the verification gate: build, types, lint, tests, secret check, and a reread of the diff. The next stage does not start on top of a failed one. Then report what can now be tried and what is not finished, and continue to the next stage.

**When reality differs from the plan:** record small technical adjustments under Changes and continue. If it touches scope, data model, cost, or security, stop and ask. The earlier approval was for the old plan.

Plan approval does not cover actions that are hard to undo, such as production deploys, deleting data, or destructive migrations. Ask separately, right before doing them.

## Stage 5: Close

Run a full check, ideally with the `bug-hunter` skill. Report honestly: what is done, what is not, and technical debt taken on deliberately.

## Resuming an old plan

Read the plan file, compare its ticks with the actual state of the code, then continue from the first task not proven done. If the status is still `DRAFT`, ask for approval first.

## Anti-patterns

- Tasks such as "clean up the code" or "handle errors" without completion criteria.
- Leaving all tests and security to the last stage.
- Naming files or functions you have not looked at.
- Ticking tasks that have not been proven.
- Widening the scope "while we're at it".

## Related skills

`tech-oracle` if the technology has not been chosen, `backend-guardian`, `frontend-crafter`, and `design-maestro` for execution, `bug-hunter` to close. All are optional.
