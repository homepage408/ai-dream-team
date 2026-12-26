# Turning designs into code

The goal is a result that matches the design at the sizes that were drawn, and still makes sense at the sizes that were not.

## 1. Read the design before typing
- If you have Figma access, take the real values: spacing, sizes, colors, fonts, auto layout. If you only have an image, measure from an element of known size and say that the values are estimates.
- Find the system: spacing scale, type scale, colors, radii, grid. Odd values such as 23px are usually oversights; ask, or round to the scale and mention it.
- Mark repeating parts as components, along with their variants.
- Note what was not drawn: hover, focus, error, empty, long text, sizes between two breakpoints. Decide sensibly and report your decisions.

## 2. Tokens first
Map to the project's existing tokens. If there are none, create CSS variables named by function (`--color-text-muted`), not appearance (`--gray-500`), so dark mode and rebranding are easy.

## 3. Build from the outside in
Page skeleton, then sections, then components, then details. Get the layout right first, decoration later.

- **Grid** for two dimensions, **flex** for one direction. `gap` for spacing between siblings, not individual margins.
- Avoid fixed heights on text containers. Use `min-height`.
- `min-width: 0` on flex or grid children that contain long text.
- `max-width` in `ch` for paragraphs, around 60-75 characters.
- `clamp()` for fluid sizes. Container queries for components used in many places.
- `aspect-ratio` and `object-fit` for images.
- `dvh` or `svh` instead of `vh` on mobile; mind the safe area.
- Absolute positioning only for elements that really overlap.
- Breakpoints are set by when the content starts to break, not by device names.

## 4. Details that make the result look polished
- Line height and font weight match the design. Load only the fonts and weights in use, `font-display: swap`, with adjusted fallback font metrics.
- Icons optically aligned with text. SVG icons use `currentColor`.
- Nested radii: the inner radius equals the outer radius minus the padding.
- Numbers in tables use `font-variant-numeric: tabular-nums` and align right.
- Modern images (AVIF, WebP) with `srcset`, `width`, and `height`.

## 5. Test with unfriendly data
A 60-character name, a word without spaces, a ten-digit price, number and date formats from other locales, lists of 0, 1, and 500 items, images that fail to load, 200% zoom, enlarged text.

## 6. Compare
Take a screenshot at the same width as the design, put them side by side, then fix from the largest difference down: layout, spacing, type, color, detail. Repeat until the only differences are intentional, and report those.

## Cross-platform mobile
React Native and Flutter: respect the safe area and keyboard, virtualize long lists, 44pt (iOS) and 48dp (Android) touch targets, support system text size, test on both platforms.
