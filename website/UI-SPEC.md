# UI spec: capsule torsos in a narrow corridor

## Audience and job

A reader in crowd simulation or character animation, most likely the paper's authors, who has two minutes. The page answers: did the capsule versus disc result hold in an independent reimplementation, what changed when we did it, and can I check one corridor width myself.

## Direction

- Product: an independent study of one rotation rule in a capsule crowd model, with a width-by-width inspector.
- Character: exact, quiet, architectural.
- World: an egress floor plan. Walls are black ink lines, the corridor is drawn to scale from above, and markings sit on it in red pencil the way a plan checker marks a drawing.
- Moment: the plan view of two capsule torsos passing in the corridor, each drawn at its measured mean peak rotation.
- Signature: the half-width line, a thin dashed red line along the corridor centre. A torso fits when its cross width stays inside its own half. It appears only in the plan view.

## Type pairing

Iowan Old Style for headings (a book face that suits a plan sheet title block), Avenir Next for text, labels and controls, Menlo for figures in the evidence lists and chart labels. All three ship with macOS; fallbacks are Georgia, Helvetica Neue and ui-monospace. Weights 400 and 500 only. Figures use tabular-nums.

## Palette with contrast

Neutrals are a warm paper ramp; the accent is red pencil #881100, used for the continuous rule, the selected width and the primary action. Eq. 2 is drawn in graphite (secondary ink), discs in muted ink with a dashed outline. Every pair is listed in palette.json with its kind; the lowest text pair is 6.11 to 1 (light muted on page) and 6.15 to 1 in dark. Dark mode follows prefers-color-scheme and uses #ff9178 as the accent ink.

## Spacing

4px grid. Page edge 24 (mobile) to 32, section gap 64, inside a group 8 to 16. Cards 20 padding, 12 radius; controls 8 radius, 44 minimum height.

## Layout archetype

Egress plan split. First screen: question, what the paper showed, our finding with its denominator, the disc control and one action on the left; the plan view at width 6.0 on the right. Below, in order: the paper, the reproduction, the extension with the one measured chart, the width inspector (the single application view), then disclosures for methods and limits, evidence, sources and licenses. Everything stacks into one column under 60rem and at 200% text.

## Signature visualisation

Plan view SVG, corridor walls at the chosen width to one fixed scale, two agents passing. Each capsule is a stadium of length l + 2r and thickness 2r with r = 1 and l = 2 (Table 1), rotated by the measured mean peak rotation for that rule and width. Disc agents are circles of radius l/2 + r. Three lanes in the inspector: Eq. 2 as printed, the continuous rule, discs.

## The measured chart

Mean peak rotation by width for Eq. 2 and the continuous rule (claim C7), points labelled directly with their values, the selected width marked. No axis numbers beyond the zero line, so every figure on the chart is a claim value.

## Control states

Width buttons are a radio group (aria-pressed, arrow keys move the choice). Hover is a surface step, focus is a 3px ring in accent ink, selected is the accent outline plus a filled dot. Play becomes Pause while stepping. Disabled is never used.

## Motion

One action moves things: Step through widths, user started, four steps at 1.2 s, pauses on hidden tabs, hidden under reduced motion (the inspector then works by buttons alone). Capsule rotation changes with a 200 ms transform transition, none under reduced motion. No entrance animation.

## Copy tone

Plain, specific, denominators on every count, the setting named in every heading. The first screen leads with the question and the paper's result. The Eq. 2 difference sits in the extension section and is framed as a difference in setup. No exclamation marks, no trailing periods on labels.

## References used

1. Architectural egress and life-safety plans: walls as heavy ink, measured dimensions in a second colour; decided the plan view and the red-pencil accent.
2. The paper's own Figure 8 (capsules versus discs in a corridor): decided that the visual is a top view of two agents, not an abstract chart.
3. Unslop by Damir Sokolovsky (signs.md): quiet chrome, one bright element, one accent per chart, direct labels; decided the restraint around the plan view.
4. Tufte-style direct labelling on small line charts: decided to label points instead of drawing a numbered axis.
