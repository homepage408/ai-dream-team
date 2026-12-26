# Adapting design to platform and technology

A good design that fights its platform will feel foreign or be expensive to build. Read the matching part before designing. Checked December 2026; platform guidelines change, so check the official source.

## Know first

From the project or the user: target platforms, framework and UI library, existing tokens, main screen sizes, and who will build it. If there is already a design system, extend it; do not create a second one.

## Platform conventions

| Platform | Follow | Avoid |
|---|---|---|
| iOS | Human Interface Guidelines, bottom tab bar, swipe to go back, Dynamic Type, SF Symbols. Since iOS 26 system components use Liquid Glass | Imitating the glass effect by hand; a hamburger menu for main navigation |
| Android | Material 3, back gesture, edge-to-edge, dynamic color when it suits the brand | iOS-style back buttons, content hidden under system bars |
| Web | Links that open in new tabs, meaningful URLs, keyboard, wide and narrow screens | Altering scroll behavior, hiding actions behind hover only |
| Desktop | Shortcuts, menus, resizable windows, higher density, right click | A stretched mobile layout |
| Tablets and foldables | Two panes, layout that follows window width | One giant column |
| TV and kiosk | Very clear focus, large text, safe area, large targets | Long text, hidden gestures |
| Watch | One piece of information, one action, readable at a glance | Shrinking a phone screen |
| Email | One column, readable without images, safe in dark mode | Fonts and effects that depend on modern CSS |
| Print | CMYK, bleed, 300 dpi, test prints | Trusting on-screen color |

## The technology used to build it

- **shadcn/ui, Radix, Headless UI**: the default look is very common. Change type, radius, density, and color at the token level so it does not look like a template.
- **MUI, Ant Design, Vuetify, Bootstrap, Filament**: design within the limits of the theme. Custom components only for the signature parts.
- **Tailwind**: align the scale with the project's tokens; v4 uses `@theme` in CSS, v3 uses a configuration file.
- **Flutter**: hand over as `ThemeData` and `ColorScheme`. Material and Cupertino differ; decide between one brand look and following the platform.
- **React Native**: shadows and blur differ between platforms; do not depend on identical effects.
- **WordPress, Shopify, Webflow**: design as blocks that editors can refill, including when the title is long or the image is poor.
- **Figma**: variables for tokens, auto layout, components with variants, meaningful layer names.

## Token handoff formats

Name by function, then export to the project's format:

| Technology | Form |
|---|---|
| Web | CSS variables |
| Tailwind | `@theme` or `tailwind.config` |
| Flutter | `ThemeData`, `ThemeExtension` |
| iOS | Asset catalog and `Color` extensions |
| Android | `MaterialTheme` in Compose or `themes.xml` |
| Many platforms | JSON in the Design Tokens format (W3C Community Group), processed for example with Style Dictionary |

Include dark mode, states (hover, focus, pressed, disabled, error), and sizes for each screen width.

## Special kinds of interface

- **AI features**: show what is being done, the sources, and how to correct or cancel. Design for when it is wrong and when it is slow. High-impact actions use a preview and approval.
- **Charts**: choose the form from the question, label directly, do not distinguish by color alone, start bar axes at zero.
- **Maps**: a companion list for screen readers and small screens.
- **Point of sale and field work**: large targets, high contrast, little typing, sync status always visible.
- **Games**: text readable from playing distance, remappable controls, options for color blindness.

## Platforms not listed here

Find the official interface guidelines, look at three apps its users value, then note their navigation patterns, target sizes, and default type before designing.
