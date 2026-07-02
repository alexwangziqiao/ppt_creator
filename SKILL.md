---
name: ppt-creator
description: Create Chinese retail-banking business review PowerPoint decks from uploaded Excel, Word, Markdown, CSV, PDF, PPTX, or text materials using bundled reference PPTs, layout-registry.yaml selection rules, and layouts.md slot skeletons. Use when Codex needs to generate, adapt, or QA a specific red-and-white bank meeting deck style for retail finance, customer acquisition, branch performance, business review, or work deployment presentations.
---

# PPT Creator

## Overview

Generate a specific Chinese retail-finance meeting PPT style from source materials. Follow the same separation of concerns as `Faust-Donf/beamer-academic`: extract materials into a usable intermediate form, let the AI choose layouts through `layout-registry.yaml`, fill layout slots from `layouts.md`, then render and visually QA the deck.

This skill is not a fully deterministic PPT compiler. It provides reference decks, layout rules, layout skeletons, and helper scripts so Codex can consistently produce the target style while still using reasoning for narrative structure, chart choice, summarization, and slide-level wording.

## Core Resources

- `references/layout-registry.yaml`: canonical layout selection registry. Use it first to decide which layout fits each content unit and what slots must be filled.
- `references/layouts.md`: layout skeleton library. Load only the sections for the layouts selected from the registry unless a full audit is needed.
- `assets/reference-ppts/`: three source PPTX files used to derive the style. Use them as visual references or template sources when exact brand styling is needed.
- `scripts/extract_inputs.py`: extract Word, Excel, Markdown, CSV, PDF, PPTX, and text inputs into JSON material summaries.
- `scripts/validate_registry.py`: verify that registry layout IDs and layout skeleton IDs stay synchronized.
- `scripts/artifact_tool_deck_template.mjs`: minimal `@oai/artifact-tool` starter showing the correct Chinese font field and PPTX export/QA pattern.
- `examples/retail_assessment_methods/build-deck.mjs`: worked example for converting a retail assessment-method Word document into a red-and-white bank style PPTX.

## Workflow

### 1. Intake And Clarify

Identify the intended deck type:

- business review or operating analysis
- customer acquisition or customer management report
- leadership work deployment
- monthly or seasonal meeting material
- branch/department comparison, ranking, or special campaign report

If the user does not specify a title, audience, date, or required length, infer sensible defaults from the files. Ask only when the missing information changes the deck's purpose or approval context.

### 2. Extract Source Materials

Run the extractor before outlining whenever files are available:

```bash
python3 scripts/extract_inputs.py <file-or-folder> --out materials/source-summary.json
```

Use the JSON summary to build an internal `materials/` set:

- `materials/structure.md`: deck-level narrative, section titles, and slide candidates.
- `materials/metrics.md`: KPIs, rankings, percentage changes, comparisons, and table candidates.
- `materials/charts.md`: chart ideas with data source, dimensions, and comparison period.
- `materials/assets.md`: useful images, screenshots, logos, or source slides.
- `materials/source-summary.json`: raw extraction output from the script.

For Excel or CSV, preserve numeric context: period, branch, customer segment, product line, unit, denominator, and comparison basis. For Word or Markdown, preserve headings, bullets, tables, and executive language. For PPTX inputs, decide whether each deck is a content source, style reference, or both.

### 3. Build A Slide Plan

Create a concise outline before rendering. Use this default narrative unless the source material implies a better one:

1. Cover
2. Agenda
3. Section divider
4. Current performance / operating review
5. Driver diagnosis / gap analysis
6. Customer, product, channel, or branch deep dives
7. Key initiatives and work deployment
8. Appendix, rankings, detailed tables, or honor board
9. Closing or thanks page

For each planned slide, record:

- slide title
- key message
- selected `layout_id`
- slots and source evidence for each slot
- chart/table/image requirements
- any unresolved data gaps

If the deck has an agenda/contents page and the agenda divides the material into sections, create a corresponding section-divider slide for every agenda section before that section's body slides. Do not use a contents page with section labels such as "第一节/第二节" or numbered chapter items unless the deck also includes matching section divider PPT pages.

When the deck is long, ask the user to confirm the outline before building the PPTX.

### 4. Select Layouts

Use `references/layout-registry.yaml` as the decision table:

- Match the content intent to each layout's `when` rule.
- Prefer layouts whose required slots can be filled from source materials.
- Respect `position`, `max_per_deck`, `max_consecutive`, `min_items`, and `max_items` constraints.
- Use cover layouts only once unless the user asks for multiple deck variants.
- Use section divider layouts only at real narrative boundaries.
- Use appendix/table-heavy layouts for dense supporting material instead of overloading body slides.

Then load the matching sections from `references/layouts.md` and fill the slots.

### 5. Generate The Deck

When creating a PPTX in Codex, use the available presentation tooling for `.pptx` creation and rendering. Treat the layout skeletons as renderer-neutral coordinates on a 1280 x 720 canvas; convert them to the active tool's coordinate system while preserving hierarchy, alignment, color, and typography.

If using `@oai/artifact-tool`, set text fonts with `text.style.typeface`, not `fontFace` or `fontFamily`. For Chinese banking decks, prefer `typeface: "微软雅黑"` on every generated textbox/table text run when the API surface allows it. If the field is wrong, PowerPoint falls back to the theme default, often Calibri/Calibri Light.

Apply these style rules:

- Use white backgrounds with red emphasis as the default.
- Use Microsoft YaHei / `微软雅黑` for Chinese text where available.
- Keep page titles in the upper-left and bank/logo chrome in the upper-right unless the selected layout says otherwise.
- Make standard body-slide titles consistently bold across the deck; avoid mixing bold and regular title weights on comparable content slides.
- Use red for primary values and current-state emphasis; use cyan/blue sparingly for comparison series.
- Keep tables dense but legible. Use red table headers, gray grid lines, and compact Chinese labels.
- Use clear business language: conclusion first, evidence second, action third.
- Do not make generic marketing slides unless the user's materials are explicitly promotional.

### 6. QA Before Delivery

Always run:

```bash
python3 scripts/validate_registry.py
```

For a generated PPTX, render representative slides and inspect:

- cover, agenda, first section divider, one chart slide, one table slide, one dense analysis slide, and closing slide
- if an agenda/contents page contains sectioned items, every listed section has a matching section-divider slide in the same order
- standard body-slide titles use a consistent bold weight across comparable content slides
- text overflow, clipped table labels, unreadable chart axes, missing logo, inconsistent red accents
- font declarations for Chinese text; inspect the exported PPTX XML or PowerPoint font picker and confirm `微软雅黑` was applied instead of falling back to Calibri
- factual consistency between source materials and slide claims
- whether every chart/table has a clear comparison period and unit

If rendering tools are unavailable, still run structural validation and state that visual QA could not be completed.

## Output Contract

Deliver:

- the generated `.pptx`
- a brief source-and-layout note: input files used, number of slides, selected layout families, and any assumptions
- validation status, including whether visual rendering was checked

If source data is incomplete, produce a usable draft and mark inferred or placeholder values clearly in speaker notes or a separate assumptions note.
