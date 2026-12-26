# Plan: [name]

Status: DRAFT <!-- DRAFT | APPROVED | IN PROGRESS | DONE -->
Date: [date]

## Goal
[What users can do once this is finished, 1-3 sentences]

## Out of scope
- [what will not be done]

## Project state
- Stack and versions: [from the manifest and lockfile]
- Baseline: [test, lint, and build results before changes]
- Affected parts: [modules, other consumers]

## Fixed requirements
- [exact limits, wording, versions, copied from the request]

## Assumptions
- [assumption; correct me if wrong]

## Decisions needed
| Question | Options | Suggestion and reason |
|---|---|---|

## Approach
Existing solutions: [use / wrap / build, and the reason]

[Core design: data flow, data model changes, API, screens. Include rejected alternatives and why.]

## Security and data
- Sensitive data:
- Who may access what:
- How this feature could be abused, and the prevention:

## Stages

### Stage 1: [result that can be tried]
- [ ] 1.1 [task]
  - Files: [path]
  - Depends on: [none / task number]
  - Receives: [names and types from earlier tasks]
  - Provides: [names and types later tasks rely on]
  - Risk: [low / medium / high]
  - Done when: [command to run and expected result]
- [ ] 1.2 [task]. Done when: [...]

### Stage 2: [result that can be tried]
- [ ] 2.1 [task]. Done when: [...]

## Surprising inputs
| Condition | Expected behavior | Tested in task |
|---|---|---|

## Test strategy
- Unit: [logic]
- Integration: [flows between parts]
- End-to-end: [most important user flows]

## Release and rollback
[Migration, feature flag, deploy order, rollback]

## Risks
| Risk | Impact | Prevention |
|---|---|---|

## Changes during the work
- [date: what changed and why]
