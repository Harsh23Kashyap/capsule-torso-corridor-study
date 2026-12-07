# Unslop review

Checklist: Unslop by Damir Sokolovsky, CC BY 4.0, commit 620163e (signs.md). Screens reviewed as images: desktop-home.png after the first QA run, then a combined crop of tablet-text-200.png and phone-text-250.png after the fixes. Three image views in total.

## Direction

- Product: an independent study of one rotation rule in a capsule crowd model, with a width inspector.
- Character: exact, quiet, architectural.
- World: an egress floor plan, black ink walls, red pencil markings.
- Moment: the plan view of two torsos passing, drawn at their measured mean peak rotation.
- Signature: the dashed red half-width line along the corridor centre, used only in plan views.

## Signs found and fixed

- Type: hyphens: auto split the formula "arccos" across lines and broke words such as "cap-sule" on desktop. Formulas now sit in a mono span with manual hyphenation, and automatic hyphenation is off above 40rem (kept below it so 250% text does not squeeze).
- Layout: in the inspector lanes the label/value list squeezed values into a narrow second column ("10 of 10" over "starts"). The lane lists now stack label above value.
- Copy and layout: a "Saved results loaded" line stayed on screen between the hero and the paper section. The status line now empties after loading (the loading and error states are unchanged).
- Overflow: at 250% text on a phone the heading word "reimplementation" ran past the viewport. The heading now reads "rebuilt in NumPy".

## Signs checked and absent

No hue gradients, gradient text, glows, colour blobs, emoji, badges, uppercase tracked labels, exclamation marks, italic emphasis or looping motion. One accent (#881100 light, #ff9178 dark) marks the continuous rule, the selected width and the primary action. Weights are 400 and 500. Figures use tabular numerals. The chart has one accent series, a neutral series, a muted grid and direct value labels with no numbered axis.

## Left as is

- Chart value labels are fixed-size SVG text, so at 200% page text they stay small relative to the prose; they scale with the chart width and remain legible in the tablet crop.
- At phone width the two hero plan views stack above the text, which makes the first screen long; the question and finding still come first in reading order.

## QA runs

The first full QA run failed 1 of 40 checks (phone 250% overflow, the heading above). The second run after the Unslop fixes failed 2 of 40 (a visually hidden status line tripped the narrow-column check); that approach was replaced, and the third run passed 40 of 40. A fourth run after a heading wording change (naming the cohort and the development baseline separately) also passed 40 of 40. Earlier reports are in qa/history.
