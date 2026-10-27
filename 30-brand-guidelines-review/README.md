# Slipstream brand guidelines — balanced review
22 October 2026

[Open the editable Figma draft](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=47-2616) · [Three-page PDF](Slipstream-Brand-Guidelines-Review-01.pdf)

First three representative pages of the planned guide:

1. Dark cover with restrained red accents.
2. Off-white logo system with original, light, monochrome and reversed symbols.
3. Off-white colour and typography reference using Inter and the current product palette.

This is the review stage agreed before expanding to the full guide. The remaining pages—logo usage, detailed colour/type rules, imagery, digital applications and handoff—are not yet built. The combined foundations page is a visual sample; full sections may be separated as the guide expands.

## Editability and preservation

All page headings, body copy, swatches, rules and logo paths are native Figma layers. Logo examples use local component instances, with the existing source logo geometry preserved. There are no raster/image fills in these three pages. The PDF was exported from Figwright and combined as three landscape A4 pages; Figma is the editable source.

Original six image-based guideline pages at frame 25:451 and the existing app screens were not changed. The new review section is 45:2585. Related component masters are positioned separately on the same canvas.

## Working decisions

The current product red #FA0737 is shown as a working UI colour. The existing logo's source red colours are preserved, so this draft does not silently approve a new canonical logo colour. Reconciliation remains open. Inter follows the current UI; the earlier PDF's Manrope marketing proposal has not been adopted or used to refont the app.

No untested numerical logo minimum or undefined clear-space rule has been presented as final. Those require dedicated examples and checks in the next pass.

## Checks

All three pages were visually inspected. The structure audit found 47 native text layers, 48 vector layers within logo instances and zero image-filled nodes. All text uses Inter, and no text falls outside its immediate parent. Final page previews are in previews/; continuation IDs and the audit are in the JSON files.

The Figma write service initially returned automatic approval-review timeouts. After resuming with bounded direct batches, all final updates and exports completed through the installed Figwright MCP. No official Figma MCP write was used.

