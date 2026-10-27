# Slipstream — font shortlist and responsive behaviour

Checked **26 October 2026** against primary sources. Visual rankings below are design recommendations, not measured usability results.

## Font shortlist

Keep **Inter for body copy, news, metadata and controls** while testing a new display face against Manrope. No whole-app font replacement is proposed before review.

| Font | Character and proposed use | Recommendation |
|---|---|---|
| **Chakra Petch 600/700** | Squared forms with tapered corners; try page headings and the race headline. [Official specimen](https://fonts.google.com/specimen/Chakra+Petch), [source description](https://raw.githubusercontent.com/google/fonts/main/ofl/chakrapetch/DESCRIPTION.en_us.html) | **First test:** the closest match to the requested modern rectangular look. |
| **Rajdhani 600/700** | Squared, condensed, technical letterforms; useful for short titles, driver names and large numbers. [Official specimen](https://fonts.google.com/specimen/Rajdhani), [source description](https://raw.githubusercontent.com/google/fonts/main/ofl/rajdhani/DESCRIPTION.en_us.html) | **Second test:** stronger motorsport character; avoid light weights and long paragraphs. |
| **Barlow Semi Condensed 600/700** | Less angular, with transport-signage roots; try dense sports headlines and tables. [Official specimen](https://fonts.google.com/specimen/Barlow+Semi+Condensed), [source description](https://raw.githubusercontent.com/google/fonts/main/ofl/barlowsemicondensed/DESCRIPTION.en_us.html) | **Third test:** restrained and practical. |
| **Space Grotesk 600/700** | Modern proportional grotesk with distinctive details and tabular figures. [Official specimen](https://fonts.google.com/specimen/Space+Grotesk), [source description](https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/DESCRIPTION.en_us.html) | **Fourth test:** cleaner product-led alternative, less overtly sporty. |

**Oxanium** is a reserve: its official description presents a squared futuristic/game-scoreboard character. It could work for a few large statistics, but may push the app towards gaming. [Specimen](https://fonts.google.com/specimen/Oxanium), [description](https://raw.githubusercontent.com/google/fonts/main/ofl/oxanium/DESCRIPTION.en_us.html).

These are independent typefaces, not official F1 fonts. All five repository licences are **SIL OFL 1.1**: [Chakra Petch](https://raw.githubusercontent.com/google/fonts/main/ofl/chakrapetch/OFL.txt), [Rajdhani](https://raw.githubusercontent.com/google/fonts/main/ofl/rajdhani/OFL.txt), [Barlow Semi Condensed](https://raw.githubusercontent.com/google/fonts/main/ofl/barlowsemicondensed/OFL.txt), [Space Grotesk](https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/OFL.txt), [Oxanium](https://raw.githubusercontent.com/google/fonts/main/ofl/oxanium/OFL.txt). Bundling requires retaining the applicable copyright and licence notices; a public font is not “uncopyrighted”.

## Will a 390-wide design work everywhere?

**Not automatically.** A fixed Figma artboard is a reference composition, not proof of an implemented responsive app. Flutter recommends measuring available window/parent space with `MediaQuery.sizeOf` and `LayoutBuilder`, then adapting layout. [Flutter approach](https://docs.flutter.dev/ui/adaptive-responsive/general).

For this app, recommend flexible card widths, wrapping headlines, content-driven heights, scrollable content and safe-area-aware navigation. Do not shrink the entire interface proportionally to fit a narrow phone. Wider displays can use bounded content widths or additional columns. [Flutter best practices](https://docs.flutter.dev/ui/adaptive-responsive/best-practices).

Respect the platform’s text-scaling preference through `TextScaler`; a font change can alter wrapping even at the same size. [Flutter API](https://api.flutter.dev/flutter/widgets/MediaQueryData/textScaler.html).

**Suggested review matrix, not a platform guarantee:** 360/390/430 logical-pixel widths, a 320-width stress case, short-height phones, landscape/tablet, and 100%/150%/200% text. Check overflow, touch targets, contrast and long driver/news names. Device testing is required before claiming all-screen support.

