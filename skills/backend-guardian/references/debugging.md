# Finding the root cause

Read this when something is broken, failing, or slow and the cause is not already proven. The rule: no fix before the cause is known. A fix aimed at a symptom usually moves the bug.

## 1. Get a signal you can repeat

Find one command that fails because of **this** bug and would pass once it is fixed. Run it at least once before forming a theory. In rough order of preference:

1. A failing test at the level that reaches the bug.
2. A `curl` or small script against a local server.
3. A recorded request, message, or payload replayed through the code.
4. The same input through the old and the new version, comparing output.
5. `git bisect run` when it used to work.

Make it check the exact symptom, not just "no crash". Then make it fast and stable: fix the clock, seed random values, isolate the data.

**Intermittent bugs**: raise the failure rate instead of waiting for luck. Repeat it in a loop, run it in parallel, add a delay inside the suspected window. Note the rate, such as 7 out of 100, so you can tell whether a fix changed it.

**Cannot reproduce it?** Say so and list what you tried. Ask for logs, a recorded request, or access to an environment where it happens. Do not present a guess as the cause.

## 2. Shrink it

Remove input, data, configuration, and steps one at a time, rerunning after each. Stop when removing anything else makes the failure disappear. What remains points at the cause and becomes the regression test.

## 3. Read before theorizing

- The whole error and stack trace, including the first error, not only the last.
- What changed: commits, dependencies, configuration, data, traffic.
- Similar code in the project that works. List every difference.
- In a chain of components, record what enters and leaves each boundary, then look only inside the one where good input becomes bad output.
- Follow a wrong value back to where it was created. Fix it there, not where it was noticed.

## 4. Test theories

Write 3 to 5 possible causes, most likely first. Each needs a prediction: "if the pool is exhausted, raising the limit moves the failure from 20 to 40 requests". A theory that predicts nothing cannot be tested. Show the list to the user when they may know something you do not, but keep working.

Change **one** thing at a time. Undo experiments that did not help before trying the next one. Mark temporary logs with one searchable prefix so they can all be removed.

For slowness, measure first and compare with a known good baseline: query plan, profile, trace. Logs added by guesswork rarely find it.

## 5. Fix and prove

1. Turn the smallest reproduction into a test and see it fail.
2. Fix the cause with one focused change and nothing extra.
3. See the test pass, then run the original, unshrunk scenario.
4. Undo the fix briefly, or stash it, to confirm the test fails without it.
5. Search for the same mistake elsewhere.
6. Remove temporary logs and experiments.

**Three failed fixes** means the understanding is wrong, not that a fourth guess is due. Stop, write down what was learned, question the design, and discuss it with the user.

## Reporting

State the cause, the evidence for it, the fix, and what would have caught it sooner. Mask secrets and personal data in every log, request, and command you show.

## Production incidents

Restore service first: roll back, turn off the flag, or shed load. Save logs and state before restarting. Ask before any action that changes production data. Look for the root cause after users are safe.
