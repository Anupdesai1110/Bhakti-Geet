# Licences and attribution

## Texts (data/ramraksha.json, data/bhimrupi.json — fields `devanagari`, `front`, `back`)
- Shri Ramaraksha Stotram: from Sanskrit Wikisource, page "रामरक्षास्तोत्रम्", revision 403980
  (https://sa.wikisource.org/w/index.php?oldid=403980), by Wikisource contributors, licensed CC BY-SA 4.0
  (https://creativecommons.org/licenses/by-sa/4.0/).
- Bhimrupi Stotra (Samarth Ramdas): from Marathi Wikisource, page "चतुर्दश मारूती स्तोत्रे", stotra 1, revision 156943
  (https://mr.wikisource.org/w/index.php?oldid=156943), by Wikisource contributors, licensed CC BY-SA 4.0.
- **Modified.** Readings were corrected and one verse (Bhimrupi ॥१४॥) and one closing line were added from other published
  texts of these public-domain works. Every change is listed in `CORRECTIONS.md` and in the app's "माहिती व श्रेय" screen.
- The corrected texts are licensed **CC BY-SA 4.0** (share-alike), with the same attribution.
- The underlying works (Ramaraksha, traditional; Samarth Ramdas, 17th century) are in the public domain.

## Aartis (data/aarti/*.json)
- नित्यनेमावली, compiled and edited by R. D. Ranade, Academy of Comparative Philosophy and Religion, Belagavi, 1987.
- The आरत्या chapter (book pp. 46–56, fifteen aartis) is taken from Marathi Wikisource,
  page "नित्यनेमावली/आरत्या", revision 225096
  (https://mr.wikisource.org/w/index.php?oldid=225096; https://mr.wikisource.org/wiki/नित्यनेमावली/आरत्या),
  by Wikisource contributors, licensed CC BY-SA 4.0
  (https://creativecommons.org/licenses/by-sa/4.0/).
  The publisher relicensed the book CC BY-SA 4.0 (Wikimedia VRT ticket 2023060210002841).
- **Markup only.** Page headers, page numbers, wiki templates and the chapter's index numbers were removed,
  and a word split by a hyphen at the end of a printed line was rejoined. Wording, verse numbers and refrain
  markers (ध्रु / धृ) are as printed. The text was not corrected, modernized or translated.
  Kannada aartis are in Devanagari in this edition, which is how the proofread Wikisource text records them.
- These text files are CC BY-SA 4.0 (share-alike). See `data/aarti/NOTICE.md`.
  The rest of this repository keeps the notices below; that code and the other texts are not relicensed by this chapter.

## Marathi meanings (field `meaning_mr`)
AI-generated drafts, not yet reviewed by a person. No copyright is claimed; dedicated to the public domain under
CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/). Once a human reviewer rewrites them, relicense them
under CC BY-SA 4.0 in the reviewer's name.

## Illustrations (art/)
Original paintings made for this app: the Chandrabhaga ghats at Pandharpur, Sajjangad, a Deccan Maruti temple of the
kind Samarth Ramdas established, the Shri Vitthal Rukmini temple, and the Pandharpur Wari. They are original
AI-generated art. They show places and a procession at a distance, not close-up images of deities. No photograph
was copied into these files. Thumbnails in `art/thumbs/` are the same paintings, smaller, for narrow screens.
`art/chandrabhaga-ghats-sunrise-800.webp` is the same ghats painting at 800 pixels wide, for the library hero
on a phone.

## Interface icons (inline SVG symbols in index.html)
Original drawings made for this app on a 24-unit grid from plain lines and circles (list, mala, bell, info, send,
recitation, open book, page with arrow, chevrons, close, check, play and pause). No icon font or icon set is used and
nothing was traced or copied. Dedicated to the public domain under CC0 1.0. The "अ" marks are letters set in the
bundled Noto Serif Devanagari.

## Cover title lettering (covers/titles.json)
Glyph outlines of the cover title lines, made with HarfBuzz from Gotu Regular, © 2016 Ek Type
(https://github.com/EkType/Gotu), SIL Open Font License 1.1 — licence text in `fonts/OFL-Gotu.txt`.
No Gotu font file is included. See `fonts/README.md`.

## Reading font (fonts/)
Noto Serif Devanagari, Copyright 2022 The Noto Project Authors, SIL Open Font License 1.1 — full text in `fonts/OFL.txt`.
The bundled file is a subset/instance (see `fonts/README.md`). Noto has no Reserved Font Name.

## Icons (icons/)
Original artwork made for this app: the mark "॥श्री॥" set in Noto Serif Devanagari. The OFL does not restrict
images made with the font.

## Share images
Images made by the share button carry the line "मूळ पाठ: विकिस्रोत · CC BY-SA 4.0 · सुधारित"
(for a text taken from Wikibooks: "विकिबुक्स"; "सुधारित" only when the text was changed here).
