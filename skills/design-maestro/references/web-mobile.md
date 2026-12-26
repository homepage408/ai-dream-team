# Web and mobile design

## Type
- Choose by character and by readability at small sizes, and make sure the license fits. Two families are usually enough; one family with a wide range of weights is often tidier.
- Body text at least 16px on the web. Lines of 60-75 characters. Line height around 1.5 for body and 1.05-1.2 for large headings.
- Build a scale with noticeable steps. Large headings usually need slightly tighter letter spacing.
- Test with the languages the product supports. Translations can be much longer than the original; also prepare for right-to-left and non-Latin scripts when needed, and make sure the font supports them.

## Color
- Start from roles: background, surface, text, muted text, line, primary action, success, warning, danger.
- Text contrast 4.5:1, large text and interface elements 3:1. Do not convey meaning through color alone.
- Design dark mode on its own: lighter surfaces for raised elements, lower saturation. It is not an inversion.
- Working in OKLCH helps light-to-dark steps feel even.

## Spacing and layout
- One spacing scale, for example multiples of 4. Spacing within a group is smaller than spacing between groups.
- The grid may be broken once, where it matters.
- Use empty space to create emphasis, not to fill a page that lacks content.

## Landing pages
- Within five seconds visitors should know: what this is, who it is for, and what to do.
- Show the real product or its results. A simple real photo is trusted more than a stock illustration.
- The order follows the prospective buyer's doubts, not a template.
- One main call to action, repeated where people are already convinced.

## Dashboards and work apps
- Start from the decisions users make every day. What needs action comes first, summary figures later.
- Density is no enemy to people who use it eight hours a day. Alignment and consistency matter more than empty space.
- Tables: numbers align right, important columns on the left, actions within reach, statuses scannable.
- Dangerous actions: offer a chance to undo; confirmations state the consequence.

## Mobile
- Main actions within thumb reach. Touch targets 44pt on iOS, 48dp on Android.
- Respect platform habits: back gestures, bottom navigation, bottom sheets, system text size.
- One main task per screen. Ask for permissions (location, notifications) when they are needed, with a reason.
- Design for poor signal, one hand, a sunlit screen, and a keyboard covering half the display.

## Screen states
Also design: loading (a skeleton that resembles the content), empty (explain and offer a first step), error (what happened and what can be done), success, no permission, offline.

## Motion
Used to explain the origin, destination, and result of an action. Usually 150-300 ms, exits faster than entrances. One well-designed moment is worth more than animation everywhere. Provide a calm version for `prefers-reduced-motion`.

## Interface writing
- Buttons name the result: "Send order", not "Submit".
- Errors do not blame: "The phone number is 2 digits short", not "Invalid input".
- Choose one form of address and level of formality, and stay consistent.
