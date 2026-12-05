# माझी स्तोत्रे

A quiet reading surface. The verse is the page; the chrome stays out of the way.
This is the design of this app, written so a new section (the आरत्या) can sit in it
without inventing a second look.

The reading column is parchment, the ink is near-black, and one accent carries every
tap target. Spacing walks in steps of 8. Interface type is the system face (SF Pro
where the device has it, Inter when that face is installed and the system face is not).
The poems stay in the Devanagari reading face.

## Color

```yaml
canvas: "#FBF7EF"     # page, the default theme "कागद"
surface: "#FFFDF8"    # bars and sheets
ink: "#2A1E14"        # near-black, warm
ink-muted: "#5B4936"
accent: "#9A3A10"     # the only accent: links, the current row, verse numbers
rule: "#E3D7C3"
chip: "#F2EADB"
```

Two further reading themes already exist and are left as they are: पोथी (`#F1E3C6` paper)
and रात्र (`#14110E` with `#EDE3D1` ink). They reuse the same accent role. Do not add a
second accent, a gradient, or a shadow on the list or the credit.

## Type

| Use | Face | Size | Weight |
|---|---|---|---|
| Poem | Noto Serif Devanagari (the bundled subset) | the reader's chosen size, default 34px | 400 |
| Screen title | the same serif | 30px | 400 |
| List title | the same serif | 23px | 400 |
| Interface | `system-ui, -apple-system, BlinkMacSystemFont, Inter, "Segoe UI", Roboto` | 17px | 400 |
| Caption (language, credit) | the interface face | 14px | 400 |

Kannada aartis in this edition are Devanagari. `Noto Serif Kannada` and `Noto Sans Kannada`
are named after the Devanagari face so a Kannada-script glyph can fall through on a device
that already has one of those fonts. No Kannada font file is shipped.

The poem is centered, with loose line-height. Captions are the interface face, in the muted
ink, so they read as labels and not as another verse.

## Spacing and shape

Base step 8px. The list row is at least 88px tall, with 14px between the mark and the title
and 12px of vertical padding. Captions sit 8px under the section heading. The credit is a
caption, not a card.

Corners that already exist stay: 8px on the small cover mark, 14px on row and bar buttons,
18px on the library picture. Do not add a new radius for the aarti list.

## The library and the reader

The contents page is one scrolling list. स्तोत्रे come first, then आरत्या, each with a short
heading once both are present. An aarti row is the same row as a stotra: cover mark, title,
progress ring. The only addition is a 14px language caption under the title (मराठी, कन्नड, हिंदी).

The credit sits under the आरत्या heading, before the rows: work, editor, publisher, year,
`CC BY-SA 4.0 via Marathi Wikisource`, and a line that the wiki markup was cleaned and the
words were not. The same credit is on the माहिती व श्रेय page.

Opening a row uses the reader already used for the stotras: a cover, then pages you turn,
or one scrolling column. The bottom bar is the same icons (list, letters, count, recitation,
share). No new controls.

## Do

- Keep the poem larger than everything around it.
- Use the existing accent for the current row, links, and the language caption's parent text.
- Prefer the icons already in the bar over new text buttons.
- Let a long title wrap. Do not truncate the first line of an aarti.

## Don't

- Don't restyle the stotra rows, the reader bar, or the three themes to make the aartis match something else.
- Don't add a second accent, a gradient, a drop shadow, or a decorative frame around a verse.
- Don't translate, modernize, or "fix" the printed wording to make a line look cleaner.
- Don't put the credit inside the row button. It is a caption with real links.
