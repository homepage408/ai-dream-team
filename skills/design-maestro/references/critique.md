# Purpose and critique

Read this before choosing a direction (part 1), and when reviewing or improving an existing design (parts 2-5).

## 1. What is this screen for?

Decide per screen, not per product. A company's landing page and its admin panel need opposite things.

| Purpose | Examples | What matters |
|---|---|---|
| **Persuade** | Landing page, pricing | A clear point of view, real proof, one action. Be bold. |
| **Operate** | Dashboard, admin, checkout | Speed, consistency, familiar patterns. The design disappears into the task. |
| **Read** | Docs, articles, help | Comfortable text, finding one's place, calm. |
| **Experience** | Portfolio, exhibition, campaign | The work leads; the interface steps back. |

For **Operate** screens:
- One type family, fixed sizes, small steps between them. Display faces do not belong in labels or data.
- Accent color only for the main action, the selection, and status.
- Known controls look and behave as expected. Originality in a date picker costs the user time.
- Every control has default, hover, focus, active, disabled, loading, and error states.
- Short transitions that show a change of state. No entrance animation on a screen people open 40 times a day.
- Try inline editing or an expanding row before a modal.

## 2. Improve or redesign?

- **Improve**: keep the identity, layout logic, copy, and behavior. Fix what is asked. Show what changed.
- **Redesign**: keep the facts, content, and functions; the old look is only information about what did not work.

If it is not clear which one the user wants, ask. Do not mix the two; polishing a direction that has been dropped is wasted work. Never replace factual text or add claims without asking.

## 3. Effort to understand

Count the "no" answers. Zero or one is healthy; four or more means the structure needs changing, not the styling.

1. Is the main task clear without reading everything?
2. Is information in small groups, with related things together?
3. Is there one decision at a time, with only a few options visible?
4. Is what the user needs on this screen, instead of remembered from the previous one?
5. Is detail hidden until it is wanted?
6. Do similar actions look and work the same everywhere?
7. Are the words those the user would use?
8. Can users always tell where they are and how to go back?

## 4. Review as specific people

Walk the main task as two or three people who fit the product, for example:
- **First-timer**: knows nothing, reads little, afraid of breaking something.
- **Daily user**: wants it done in seconds, uses the keyboard, annoyed by confirmations.
- **Under pressure**: old phone, one hand, bad signal, interrupted halfway.
- **Assistive technology user**: screen reader, zoom, or keyboard only.

For each, note where they stop, guess, or go back. That is stronger than "the layout feels busy".

## 5. Writing the critique

1. What works and should stay, so it is not lost in the next round.
2. Problems, most harmful first. Each with: where, who it hurts, why, and a concrete change.
3. One change that would improve it most.

| Level | Meaning |
|---|---|
| Blocks | People cannot finish the task, or cannot perceive the content |
| Hurts | They finish, but slowly or with mistakes |
| Polish | Noticeable only side by side |

Separate problems from taste, and say which is which. If you made the design, criticize it as if it were someone else's.

## Keeping decisions

For a product with more than a few screens, offer to record the decisions in `DESIGN.md`: purpose per screen type, color roles with values, type scale, spacing, component rules, wording, and what is deliberately avoided, with reasons. Read that file first next time.
