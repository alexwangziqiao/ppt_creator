# Retail Business Review PPTX Layout Library

This file defines PPTX layout skeletons extracted from the reference deck

The skeletons are intentionally written as a renderer-neutral PPTX layout spec. Coordinates use a 1280 x 720 canvas in pixels. A generation agent can translate these specs to PowerPoint, artifact-tool, pptxgenjs, or another PPTX renderer while preserving the same slots and spatial hierarchy.

Several layouts are consolidated families: one `## id` heading can carry multiple `### variant: ...` skeletons. Pick the variant that matches the content; all variants share the same id and slot vocabulary.

## Design Tokens

```yaml
canvas:
  width: 1280
  height: 720
colors:
  red: "#C00000"
  red_bright: "#D71920"
  blue: "#00A6D6"
  gray: "#8C8C8C"
  dark: "#111111"
  muted: "#666666"
  light_gray: "#F3F3F3"
  table_grid: "#808080"
fonts:
  title: "微软雅黑"
  body: "微软雅黑"
  latin: "Calibri"
chrome:
  logo_top_right: [1040, 18, 175, 56]
  title_box: [64, 28, 920, 58]
  content_area: [64, 110, 1152, 560]
```

## Common Element Helpers

```yaml
logo_top_right:
  image: "{{logo}}"
  box: [1040, 18, 175, 56]
  fit: contain

standard_title:
  text: "{{title}}"
  box: [64, 28, 900, 58]
  font: {family: "微软雅黑", size: 26, bold: false, color: "#111111"}
  align: left
  valign: middle

note_bottom_left:
  text: "{{note}}"
  box: [64, 675, 780, 26]
  font: {family: "微软雅黑", size: 12, color: "#111111"}
```

---

## cover

```yaml
layout: cover
purpose: opening cover; pick a variant by deck character
variants:
  red-ribbon: meeting cover with bank-style red ribbon (operating review / deployment)
  photo-split: leadership review cover, left photo and right title
  red-gold: red-gold branded cover for customer-operation narratives
slots:
  variant: red-ribbon | photo-split | red-gold
  title: main title, 1-2 lines
  subtitle: optional short subtitle (red-ribbon)
  date: month or meeting date
  logo: brand logo
  department: issuing department (photo-split / red-gold)
  background_pattern: optional light map/grid texture (red-ribbon)
  red_wave: optional bottom red wave image (red-ribbon)
  background_photo: left-side building/city/office photo (photo-split)
  decorative_shapes: optional translucent red/gold polygons (photo-split)
  anniversary_mark: optional anniversary mark (red-gold)
  hero_visual: city/anniversary visual (red-gold)
```

### variant: red-ribbon

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - image: {slot: background_pattern, box: [520, 0, 760, 170], opacity: 0.28, optional: true}
  - image: {slot: logo, box: [70, 55, 205, 70], fit: contain}
  - shape: {type: polygon_ribbon, box: [230, 202, 1050, 185], fill: "#C00000"}
  - text:
      slot: title
      box: [470, 235, 740, 112]
      font: {family: "微软雅黑", size: 34, color: "#FFFFFF"}
      align: right
      valign: middle
  - text:
      slot: subtitle
      box: [790, 380, 400, 42]
      font: {family: "微软雅黑", size: 22, color: "#111111"}
      align: right
      optional: true
  - text:
      slot: date
      box: [930, 500, 250, 45]
      font: {family: "微软雅黑", size: 28, color: "#111111"}
      align: center
  - image: {slot: red_wave, box: [0, 525, 1280, 195], fit: cover, optional: true}
```

### variant: photo-split

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - image: {slot: background_photo, box: [0, 0, 645, 720], fit: cover}
  - shape: {type: polygon, box: [0, 300, 645, 420], fill: "#D55A73", opacity: 0.50}
  - shape: {type: polygon, box: [0, 250, 645, 300], fill: "#E6B370", opacity: 0.45}
  - shape: {type: rect, box: [535, 165, 745, 230], fill: "#FFFFFF"}
  - text: {slot: title, box: [552, 205, 660, 178], font: {family: "微软雅黑", size: 38, color: "#000000", bold: true}}
  - text: {slot: department, box: [830, 508, 220, 26], font: {family: "微软雅黑", size: 12, color: "#000000"}, align: center}
  - text: {slot: date, box: [830, 538, 220, 26], font: {family: "微软雅黑", size: 12, color: "#000000"}, align: center}
  - shape: {type: line, box: [640, 578, 560, 1], stroke: "#D9D9D9"}
```

### variant: red-gold

```yaml
skeleton:
  - background: {color: "#C91414"}
  - image: {slot: hero_visual, box: [610, 120, 585, 470], fit: contain, optional: true}
  - image: {slot: logo, box: [52, 108, 220, 70], fit: contain}
  - image: {slot: anniversary_mark, box: [315, 110, 95, 70], fit: contain, optional: true}
  - text: {slot: title, box: [52, 265, 760, 180], font: {family: "微软雅黑", size: 39, color: "#FFFFFF"}}
  - text: {slot: date, box: [280, 545, 140, 30], font: {family: "微软雅黑", size: 16, color: "#FFFFFF", bold: true}}
  - text: {slot: department, box: [52, 592, 260, 28], font: {family: "微软雅黑", size: 14, color: "#FFFFFF"}, optional: true}
```

---

## agenda

```yaml
layout: agenda
purpose: table of contents / section switch; pick a variant by template style
variants:
  highlight: simple contents, current section in red
  brand-block: formal contents with red "目录" brand block and numbered sections
slots:
  variant: highlight | brand-block
  logo: brand logo
  title_cn: usually "目录"
  title_en: usually "CONTENTS" / "Contents"
  items: list of {number, title, is_current, subitems}
```

### variant: highlight

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - text:
      slot: title_cn
      box: [470, 188, 120, 36]
      font: {family: "微软雅黑", size: 20, color: "#111111"}
      align: center
  - text:
      slot: title_en
      box: [600, 190, 160, 32]
      font: {family: "Calibri", size: 16, color: "#777777"}
      align: left
  - repeat:
      slot: items
      box_start: [490, 250, 610, 44]
      y_gap: 77
      max_items: 5
      item:
        text: "{{number}}、{{title}}"
        font:
          family: "微软雅黑"
          size: 24
          color_if_current: "#C00000"
          color_default: "#333333"
```

### variant: brand-block

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - shape: {type: line, box: [42, 79, 1215, 2], stroke: "#C00000"}
  - shape: {type: rect, box: [92, 286, 225, 88], fill: "#C00000"}
  - text: {slot: title_cn, box: [124, 302, 160, 44], font: {family: "微软雅黑", size: 33, color: "#000000", bold: true}, align: center}
  - shape: {type: rect, box: [114, 390, 173, 49], fill: "#C5B06A"}
  - text: {slot: title_en, box: [128, 400, 146, 28], font: {family: "Calibri", size: 21, color: "#000000"}, align: center}
  - repeat:
      slot: items
      box_start: [420, 185, 720, 82]
      y_gap: 112
      item:
        number_font: {family: "Calibri", size: 26, color: "#C00000", bold: true}
        title_font: {family: "微软雅黑", size: 23, color: "#111111", bold: true}
        subitem_font: {family: "微软雅黑", size: 13, color: "#666666"}
```

---

## section-divider-redline

```yaml
layout: section-divider-redline
purpose: centered chapter divider with red horizontal rule
slots:
  logo: brand logo
  section_title: chapter title
  section_number: optional part number
  agenda_items: list of chapter topics
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - text: {slot: section_title, box: [430, 246, 805, 52], font: {family: "微软雅黑", size: 27, color: "#111111"}}
  - shape: {type: rect, box: [434, 302, 846, 29], fill: "#C00000"}
  - bullet_list: {slot: agenda_items, box: [505, 430, 600, 110], bullet_symbol: "n", font: {family: "微软雅黑", size: 20, color: "#111111"}}
```

---

## kpi-chart-row

```yaml
layout: kpi-chart-row
purpose: narrative bullets plus parallel charts; pick a variant by emphasis
variants:
  chart-row: 2-4 parallel trend charts under summary bullets
  metric-band: specialty review with a red conclusion band over 2-4 small charts
slots:
  variant: chart-row | metric-band
  title: page title
  summary_bullets: 2-5 sentences
  charts: list of {title, type, data, highlight_last}   # chart-row
  metric_cards: list of {title, unit, chart, delta_label}  # metric-band
  band_title: red ribbon conclusion (metric-band)
  unit_note: optional unit label
  note: optional footnote
  logo: brand logo
```

### variant: chart-row

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - bullet_list:
      slot: summary_bullets
      box: [84, 145, 1060, 98]
      bullet_symbol: "p"
      font: {family: "微软雅黑", size: 17, color: "#222222"}
      line_spacing: 1.25
  - text:
      slot: unit_note
      box: [74, 278, 190, 24]
      font: {family: "微软雅黑", size: 12, color: "#555555"}
      optional: true
  - chart_grid:
      slot: charts
      box: [70, 300, 1140, 345]
      columns: auto
      max_items: 4
      chart_style:
        historical_color: "#00A6D6"
        current_color: "#C00000"
        axis_color: "#D9D9D9"
        label_color: "#222222"
        title_font_size: 15
  - use: note_bottom_left
```

### variant: metric-band

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - bullet_list:
      slot: summary_bullets
      box: [84, 84, 1080, 148]
      bullet_symbol: "p"
      font: {family: "微软雅黑", size: 15, color: "#111111"}
  - shape:
      type: rect
      box: [300, 252, 680, 39]
      fill: "#C52B24"
      optional_if_empty: band_title
  - text:
      slot: band_title
      box: [300, 258, 680, 28]
      font: {family: "微软雅黑", size: 19, color: "#FFFFFF", bold: true}
      align: center
      optional: true
  - chart_grid:
      slot: metric_cards
      box: [30, 310, 1220, 330]
      columns: auto
      max_items: 4
      card_style:
        border: "#E5E5E5"
        chart_current_color: "#C52B24"
        chart_previous_color: "#8C8C8C"
        delta_color: "#C00000"
  - text:
      slot: note
      box: [64, 660, 980, 25]
      optional: true
```

---

## kpi-progress-bars

```yaml
layout: kpi-progress-bars
purpose: task completion rates and status
slots:
  title: page title
  summary_bullets: 1-3 key observations
  metrics: list of {label, target, actual, rate, status}
  note: optional data date
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - bullet_list:
      slot: summary_bullets
      box: [84, 122, 1000, 76]
      bullet_symbol: "p"
      font: {family: "微软雅黑", size: 17, color: "#222222"}
  - table:
      slot: metrics
      box: [260, 240, 900, 390]
      columns:
        - {key: label, width: 230, align: left}
        - {key: target, width: 120, align: right}
        - {key: actual, width: 120, align: right}
        - {key: rate_bar, width: 300, align: left}
        - {key: rate, width: 90, align: right}
      style:
        header_fill: "#E57570"
        bar_color_default: "#C52B24"
        bar_color_warning: "#0070C0"
        grid: none
        font_size: 14
  - use: note_bottom_left
```

---

## trend-peer-benchmark

```yaml
layout: trend-peer-benchmark
purpose: internal trend plus peer benchmark table
slots:
  title_prefix: business line
  title_suffix: page topic
  trend_charts: 1-3 compact charts
  benchmark_table: peer comparison table
  insight: conclusion paragraph
  unit_note: optional unit
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{title_prefix}}：", box: [64, 40, 190, 36], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [245, 40, 780, 36], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - chart_grid: {slot: trend_charts, box: [65, 135, 480, 305], columns: auto, max_items: 3, chart_style: {current_color: "#C00000", comparison_color: "#8C8C8C"}}
  - table: {slot: benchmark_table, box: [565, 120, 640, 360], style: {header_fill: "#C00000", header_color: "#FFFFFF", grid_color: "#808080", font_size: 10}}
  - text: {slot: insight, box: [68, 505, 1110, 92], font: {family: "微软雅黑", size: 15, color: "#111111"}}
```

---

## financial-waterfall

```yaml
layout: financial-waterfall
purpose: financial bridge from revenue/cost/risk cost to profit
slots:
  title_prefix: topic prefix
  title_suffix: topic suffix
  waterfall_items: list of {label, value, type}
  insight: explanation text
  note: footnote
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{title_prefix}}：", box: [64, 40, 180, 36], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [240, 40, 760, 36], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - waterfall_chart: {slot: waterfall_items, box: [90, 130, 820, 360], style: {start_fill: "#8C8C8C", increase_fill: "#C00000", decrease_fill: "#F2A6A0", total_fill: "#C00000"}}
  - text: {slot: insight, box: [935, 145, 275, 245], font: {family: "微软雅黑", size: 16, color: "#111111"}}
  - text: {slot: note, box: [70, 610, 1120, 62], font: {family: "微软雅黑", size: 10, color: "#555555"}, optional: true}
```

---

## metric-card-matrix

```yaml
layout: metric-card-matrix
purpose: two-period customer metric cards
slots:
  title_prefix: topic prefix
  title_suffix: topic suffix
  intro: short narrative
  left_group_title: first period/group title
  right_group_title: second period/group title
  metric_cards: list of {group, label, completion_rate, value, delta}
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{title_prefix}}：", box: [64, 40, 170, 34], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [225, 40, 760, 34], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - text: {slot: intro, box: [80, 105, 1080, 64], font: {family: "微软雅黑", size: 15, color: "#111111"}}
  - card_grid: {slot: metric_cards, box: [80, 240, 1120, 360], columns: 4, group_by: group, card_style: {border: "#D9D9D9", completion_color: "#C00000"}}
```

---

## text-chart-split

```yaml
layout: text-chart-split
purpose: explanation on left, single chart on right
slots:
  title: page title
  lead: strong sentence
  left_bullets: list of observations/actions
  chart: chart object
  note: optional note
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: lead
      box: [50, 120, 650, 72]
      font: {family: "微软雅黑", size: 18, bold: true, color: "#111111"}
      optional: true
  - bullet_list:
      slot: left_bullets
      box: [50, 230, 600, 360]
      bullet_symbol: "p"
      font: {family: "微软雅黑", size: 17, color: "#111111"}
      line_spacing: 1.4
  - chart:
      slot: chart
      box: [735, 230, 480, 337]
      style:
        current_color: "#C52B24"
        comparison_color: "#8DA5C8"
        axis_color: "#D9D9D9"
  - use: note_bottom_left
```

---

## table-with-chart-note

```yaml
layout: table-with-chart-note
purpose: structured product/business analysis with table and optional chart
slots:
  title: page title
  headline: one-sentence finding
  table: rows and columns
  chart: optional chart
  callouts: optional key numbers
  note: optional note
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: headline
      box: [84, 118, 1080, 54]
      font: {family: "微软雅黑", size: 18, color: "#111111"}
  - table:
      slot: table
      box: [80, 190, 680, 430]
      style:
        header_fill: "#C00000"
        header_color: "#FFFFFF"
        grid_color: "#808080"
        font_size: 11
        highlight_color: "#C00000"
  - chart:
      slot: chart
      box: [790, 210, 360, 300]
      optional: true
  - callout_list:
      slot: callouts
      box: [790, 520, 360, 90]
      font: {family: "微软雅黑", size: 16, color: "#C00000", bold: true}
      optional: true
  - use: note_bottom_left
```

---

## full-table

```yaml
layout: full-table
purpose: large ranking, target, or rule table
slots:
  title: page title
  subtitle: optional line above table
  table: table data
  highlights: row/column/cell highlight rules
  note: optional note
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: subtitle
      box: [90, 105, 980, 34]
      font: {family: "微软雅黑", size: 20, bold: true, color: "#111111"}
      optional: true
  - table:
      slot: table
      box: [74, 128, 1105, 520]
      style:
        header_fill: auto
        header_color: "#111111"
        grid_color: "#000000"
        grid_width: 1
        font_size: 15
        align: center
        first_three_rows_color: "#C00000"
        target_value_color: "#C00000"
  - text:
      slot: note
      box: [74, 655, 1000, 34]
      font: {family: "微软雅黑", size: 12, color: "#111111"}
      optional: true
```

---

## table-analysis-split

```yaml
layout: table-analysis-split
purpose: data table with right-side business interpretation; pick a variant
variants:
  generic: left table + red conclusion title + insight blocks
  branch-diagnostic: branch diagnostic matrix vs peer/bank average + strengths/weaknesses/recommendations
slots:
  variant: generic | branch-diagnostic
  title: page title (generic)
  branch_name: branch name (branch-diagnostic)
  title_suffix: e.g. "经营分析" (branch-diagnostic)
  table: left table / diagnostic_table
  insight_title: red conclusion title (generic)
  insight_blocks: list of {heading, bullets} (generic)
  strengths: optional list (branch-diagnostic)
  weaknesses: optional list (branch-diagnostic)
  recommendations: optional list (branch-diagnostic)
  note: optional note
  logo: brand logo
```

### variant: generic

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - table:
      slot: table
      box: [30, 118, 745, 520]
      style:
        header_fill: "#C00000"
        header_color: "#FFFFFF"
        grid_color: "#808080"
        font_size: 11
        red_metric_columns: true
        subtotal_fill: "#E5E5E5"
  - text:
      slot: insight_title
      box: [790, 125, 420, 60]
      font: {family: "微软雅黑", size: 18, color: "#C00000", bold: true}
  - repeat:
      slot: insight_blocks
      box_start: [790, 200, 410, 95]
      y_gap: 132
      max_items: 4
      item:
        heading_font: {family: "微软雅黑", size: 16, color: "#111111", bold: true}
        body_font: {family: "微软雅黑", size: 14, color: "#111111"}
  - text:
      slot: note
      box: [40, 654, 730, 36]
      font: {family: "微软雅黑", size: 12, color: "#111111"}
      optional: true
```

### variant: branch-diagnostic

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{branch_name}}：", box: [64, 36, 240, 38], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [300, 36, 440, 38], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - table: {slot: table, box: [45, 112, 910, 360], style: {header_fill: "#C00000", header_color: "#FFFFFF", grid_color: "#808080", font_size: 9}}
  - analysis_blocks: {slots: [strengths, weaknesses, recommendations], box: [980, 120, 230, 350], body_font: {family: "微软雅黑", size: 12, color: "#111111"}}
  - text: {slot: note, box: [55, 505, 1120, 90], font: {family: "微软雅黑", size: 9, color: "#555555"}, optional: true}
```

---

## target-allocation-table

```yaml
layout: target-allocation-table
purpose: target announcement and branch allocation
slots:
  title: page title
  target_number: headline number
  target_unit: unit
  rule_text: allocation logic
  allocation_table: grouped branch table
  special_note: note or coefficient explanation
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      text: "二季度增长目标："
      box: [70, 118, 220, 30]
      font: {family: "微软雅黑", size: 17, color: "#111111", bold: true}
  - text:
      slot: target_number
      box: [285, 104, 130, 48]
      font: {family: "Calibri", size: 34, color: "#C00000", bold: true}
      align: center
  - text:
      slot: target_unit
      box: [410, 118, 100, 30]
      font: {family: "微软雅黑", size: 17, color: "#111111"}
  - text:
      slot: rule_text
      box: [70, 165, 590, 76]
      font: {family: "微软雅黑", size: 15, color: "#111111"}
  - table:
      slot: allocation_table
      box: [670, 130, 465, 500]
      style:
        header_fill: "#C00000"
        group_fill: "#F2F2F2"
        grid_color: "#808080"
        font_size: 11
  - callout:
      slot: special_note
      box: [70, 600, 560, 50]
      fill: "#FFFFFF"
      stroke: "#C00000"
      font: {family: "微软雅黑", size: 14, color: "#111111"}
      optional: true
```

---

## dual-model-table

```yaml
layout: dual-model-table
purpose: model table plus operating-system explanation
slots:
  logo: brand logo
  title: page title
  top_bullets: 1-3 bullets
  left_title: left model title
  left_table: table
  right_title: right model title
  right_blocks: 3-4 explanation blocks
  note: footnote
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - bullet_list: {slot: top_bullets, box: [42, 100, 1130, 84], bullet_symbol: "brand_icon", font: {family: "微软雅黑", size: 17, color: "#111111"}, highlight_color: "#C00000"}
  - text: {slot: left_title, box: [100, 218, 528, 30], font: {family: "微软雅黑", size: 17, color: "#000000"}, align: center, fill: "#C00000"}
  - table: {slot: left_table, box: [50, 405, 660, 238], style: {header_fill: "#C9844A", header_color: "#FFFFFF", grid_color: "#000000", font_size: 11}}
  - text: {slot: right_title, box: [795, 218, 430, 30], font: {family: "微软雅黑", size: 17, color: "#000000"}, align: center, fill: "#C00000"}
  - repeat: {slot: right_blocks, box_start: [790, 275, 405, 78], y_gap: 105, item: {heading_font: {family: "微软雅黑", size: 15, color: "#C00000", bold: true}, body_font: {family: "微软雅黑", size: 14, color: "#111111"}}}
```

---

## strategy-cards

```yaml
layout: strategy-cards
purpose: N parallel cards (marker + title + body); pick a variant by count/marker
variants:
  quadrants: 3-4 numbered strategy cards in quadrant positions, optional center claim
  five-cards: 5 lettered (A-E) staggered strategy path cards
  pillars: exactly 3 support pillars with top connector
  factor-cards: 3-5 driver/factor cards in an auto grid with red heading fill
  icon-roadmap: 3-4 icon + title + body workstream cards
slots:
  variant: quadrants | five-cards | pillars | factor-cards | icon-roadmap
  title / title_prefix / title_suffix: page title (factor-cards uses prefix/suffix)
  lead: opening statement (optional)
  top_findings: optional red-emphasis bullets (five-cards)
  center_claim: optional center message (quadrants)
  cards: list of card items; fields depend on variant
    quadrants: {number, title, body}
    five-cards: {letter, title, body}
    pillars: {title, body}
    factor-cards: {title, body}
    icon-roadmap: {icon, title, body}
  logo: brand logo
```

### variant: quadrants

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: lead
      box: [70, 118, 1110, 70]
      font: {family: "微软雅黑", size: 17, color: "#111111"}
      optional: true
  - text:
      slot: center_claim
      box: [465, 330, 350, 80]
      font: {family: "微软雅黑", size: 22, color: "#C00000", bold: true}
      align: center
      optional: true
  - repeat:
      slot: cards
      positions:
        - [100, 220, 410, 150]
        - [760, 220, 410, 150]
        - [100, 480, 410, 150]
        - [760, 480, 410, 150]
      item:
        number_badge: {size: 46, fill: "#C00000", font_color: "#FFFFFF"}
        title_font: {family: "微软雅黑", size: 18, color: "#C00000", bold: true}
        body_font: {family: "微软雅黑", size: 15, color: "#111111"}
```

### variant: five-cards

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - bullet_list: {slot: top_findings, box: [42, 88, 1150, 112], bullet_symbol: "brand_icon", font: {family: "微软雅黑", size: 17, color: "#111111"}, highlight_color: "#C00000", optional: true}
  - repeat:
      slot: cards
      positions: [[30,270,242,360], [272,300,242,360], [512,320,242,360], [754,300,242,360], [995,260,258,360]]
      item:
        letter_font: {family: "Calibri", size: 52, color: "#F06A76"}
        title_font: {family: "微软雅黑", size: 18, color: "#C00000"}
        body_font: {family: "微软雅黑", size: 13, color: "#111111"}
        border_color: "#F06A76"
```

### variant: pillars

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: lead
      box: [80, 125, 800, 42]
      font: {family: "微软雅黑", size: 20, bold: true, color: "#111111"}
  - repeat:
      slot: cards
      positions:
        - [95, 235, 320, 300]
        - [480, 235, 320, 300]
        - [865, 235, 320, 300]
      item:
        connector_top: true
        heading_font: {family: "微软雅黑", size: 20, color: "#C00000", bold: true}
        body_font: {family: "微软雅黑", size: 15, color: "#111111"}
        line_color: "#C00000"
```

### variant: factor-cards

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{title_prefix}}：", box: [64, 38, 210, 34], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [270, 38, 580, 34], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - text: {slot: lead, box: [80, 105, 1100, 58], font: {family: "微软雅黑", size: 17, color: "#111111"}}
  - card_grid: {slot: cards, box: [80, 200, 1120, 360], columns: auto, max_items: 5, card_style: {heading_fill: "#C00000", heading_color: "#FFFFFF", border: "#C00000"}}
```

### variant: icon-roadmap

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - repeat:
      slot: cards
      positions:
        - [80, 165, 500, 145]
        - [700, 165, 500, 145]
        - [80, 455, 500, 145]
        - [700, 455, 500, 145]
      item:
        icon_box: [0, 0, 120, 110]
        connector_line_color: "#D71920"
        heading_font: {family: "微软雅黑", size: 20, color: "#C00000"}
        body_font: {family: "微软雅黑", size: 14, color: "#333333"}
```

---

## resource-rules

```yaml
layout: resource-rules
purpose: incentives, resource allocation, participation rules
slots:
  title: page title
  total_resource: optional headline amount
  condition_blocks: 2-4 blocks of {title, body}
  reward_table: optional table
  note: optional note
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: total_resource
      box: [500, 120, 300, 42]
      font: {family: "微软雅黑", size: 22, color: "#C00000", bold: true}
      align: center
      optional: true
  - repeat:
      slot: condition_blocks
      positions:
        - [80, 175, 500, 150]
        - [650, 175, 500, 150]
        - [80, 380, 500, 150]
        - [650, 380, 500, 150]
      item:
        heading_font: {family: "微软雅黑", size: 18, color: "#C00000", bold: true}
        body_font: {family: "微软雅黑", size: 14, color: "#111111"}
        border_color: "#D9D9D9"
  - table:
      slot: reward_table
      box: [375, 250, 530, 280]
      optional: true
      style: {header_fill: "#C00000", header_color: "#FFFFFF", grid_color: "#808080", font_size: 12}
  - use: note_bottom_left
```

---

## campaign-step-line

```yaml
layout: campaign-step-line
purpose: stepped campaign rules, usually 2-3 stages
slots:
  title: page title
  headline_badge: optional top-left badge
  steps: list of {title, rules}
  note: optional note
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - rounded_badge:
      slot: headline_badge
      box: [92, 140, 294, 112]
      stroke: "#F07F2F"
      radius: 18
      font: {family: "微软雅黑", size: 19, bold: true, color: "#111111"}
      optional: true
  - step_line:
      slot: steps
      box: [96, 300, 1070, 280]
      max_items: 3
      line_color: "#F08A9A"
      active_color: "#C00000"
      title_font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}
      body_font: {family: "微软雅黑", size: 15, color: "#111111"}
  - text:
      slot: note
      box: [720, 632, 470, 45]
      font: {family: "微软雅黑", size: 13, color: "#111111"}
      optional: true
```

---

## financial-model-flow

```yaml
layout: financial-model-flow
purpose: business financial model and component formulas
slots:
  title_prefix: business line
  title_suffix: topic
  main_formula: formula text
  component_blocks: list of {label, formula, notes, is_core}
  feature_notes: explanatory notes
  highlight_rule: optional legend
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{title_prefix}}：", box: [64, 38, 210, 34], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [270, 38, 520, 34], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - formula: {slot: main_formula, box: [115, 105, 1040, 60], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}, operators_color: "#C00000", align: center}
  - component_flow: {slot: component_blocks, box: [70, 190, 1120, 210], style: {block_fill: "#F8F8F8", core_color: "#C00000", connector_color: "#C00000", font_size: 13}}
  - note_grid: {slot: feature_notes, box: [70, 455, 1120, 150], columns: 3, font: {family: "微软雅黑", size: 12, color: "#111111"}}
```

---

## center-source-model

```yaml
layout: center-source-model
purpose: central label connecting surrounding domains/sources; pick a variant
variants:
  two-domain: center philosophy connecting a left and right business domain
  three-source: center result formed by 2-3 resource-inventory sources
slots:
  variant: two-domain | three-source
  title_prefix: topic prefix (two-domain)
  title_suffix: topic suffix (two-domain)
  title: page title (three-source)
  lead: thesis statement / instruction
  center_label: central philosophy or result
  left_domain: {title, drivers} (two-domain)
  right_domain: {title, drivers} (two-domain)
  support_labels: optional bottom labels (two-domain)
  source_blocks: 2-3 sources with details (three-source)
  logo: brand logo (three-source)
```

### variant: two-domain

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - text: {text: "{{title_prefix}}：", box: [64, 38, 260, 34], font: {family: "微软雅黑", size: 24, color: "#C00000", bold: true}}
  - text: {slot: title_suffix, box: [320, 38, 650, 34], font: {family: "微软雅黑", size: 24, color: "#111111", bold: true}}
  - text: {slot: lead, box: [90, 110, 1050, 54], font: {family: "微软雅黑", size: 17, color: "#111111"}}
  - center_vertical_label: {slot: center_label, box: [545, 220, 190, 250], font: {family: "微软雅黑", size: 26, color: "#C00000", bold: true}}
  - domain_block: {slot: left_domain, box: [145, 225, 320, 230], align: right}
  - domain_block: {slot: right_domain, box: [815, 225, 320, 230], align: left}
```

### variant: three-source

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text: {slot: lead, box: [78, 96, 1080, 52], font: {family: "微软雅黑", size: 16, color: "#111111"}}
  - process_tri_map: {center_label: "{{center_label}}", source_blocks: "{{source_blocks}}", box: [95, 170, 1085, 430], style: {source_fill: "#F7DADA", center_fill: "#C00000", center_color: "#FFFFFF", connector_color: "#C00000"}}
```

---

## three-ring-operating-system

```yaml
layout: three-ring-operating-system
purpose: core/inner/outer ring customer operating strategy
slots:
  logo: brand logo
  title: page title
  lead: strategy statement
  rings: exactly 3 items of {name, scale, positioning, target, actions}
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text: {slot: lead, box: [78, 100, 1080, 70], font: {family: "微软雅黑", size: 16, color: "#111111"}}
  - repeat:
      slot: rings
      positions: [[70,190,350,405], [465,190,350,405], [860,190,350,405]]
      item:
        header_fill: "#C00000"
        header_font: {family: "微软雅黑", size: 20, color: "#FFFFFF", bold: true}
        body_font: {family: "微软雅黑", size: 12, color: "#111111"}
        border_color: "#F06A76"
```

---

## industry-segment-analysis

```yaml
layout: industry-segment-analysis
purpose: industry/customer segment traits and service needs
slots:
  logo: brand logo
  title: page title
  lead: analysis statement
  chart: optional industry mix chart
  segments: 3-5 items of {name, share, traits, needs}
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text: {slot: lead, box: [78, 100, 1080, 70], font: {family: "微软雅黑", size: 15, color: "#111111"}}
  - chart: {slot: chart, box: [65, 205, 430, 300], optional: true}
  - repeat: {slot: segments, box_start: [530, 180, 650, 82], y_gap: 100, item: {heading_font: {family: "微软雅黑", size: 17, color: "#C00000", bold: true}, body_font: {family: "微软雅黑", size: 13, color: "#111111"}}}
```

---

## radial-metric-map

```yaml
layout: radial-metric-map
purpose: central metric/label with radial nodes; pick a variant
variants:
  special-action: campaign/special-action overview with radial nodes and central ranking
  product-shelf: product shelf/category matrix with central count and admission directions
slots:
  variant: special-action | product-shelf
  title: page title
  intro: short paragraph (special-action)
  center_label: central ranking or overall result (special-action)
  central_metric: large product count or target (product-shelf)
  nodes: list of {label, value, icon} (special-action)
  categories: product category counts (product-shelf)
  directions: 4-6 admission directions (product-shelf)
  logo: brand logo
```

### variant: special-action

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: intro
      box: [72, 110, 1120, 80]
      font: {family: "微软雅黑", size: 17, color: "#111111"}
  - shape:
      type: ellipse_ring
      box: [180, 310, 920, 210]
      fill: "#FBE2E2"
      stroke: none
  - shape:
      type: red_swoosh_arrows
      box: [155, 295, 970, 245]
      fill: "#C52B24"
  - text:
      slot: center_label
      box: [505, 418, 270, 50]
      font: {family: "微软雅黑", size: 20, color: "#C00000"}
      align: center
  - radial_nodes:
      slot: nodes
      center: [640, 420]
      radius_x: 455
      radius_y: 170
      node_style:
        circle_size: 76
        fill: "#C52B24"
        label_font: {family: "微软雅黑", size: 18, color: "#C00000"}
        value_font: {family: "Calibri", size: 22, color: "#C00000"}
```

### variant: product-shelf

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: central_metric
      box: [510, 235, 260, 100]
      font: {family: "Calibri", size: 42, color: "#C00000", bold: true}
      align: center
  - radial_labels:
      slot: categories
      center: [640, 330]
      radius: 250
      max_items: 5
      label_font: {family: "微软雅黑", size: 17, color: "#111111"}
      value_font: {family: "Calibri", size: 22, color: "#C00000", bold: true}
  - numbered_list:
      slot: directions
      box: [780, 190, 360, 330]
      number_style: {fill: "#C00000", color: "#FFFFFF"}
      font: {family: "微软雅黑", size: 15, color: "#111111"}
```

---

## population-funnel-map

```yaml
layout: population-funnel-map
purpose: customer universe segmentation and market-space funnel
slots:
  logo: brand logo
  title: page title
  headline: core conclusion
  segments: list of {label, value, parent, type, description}
  conversion_note: optional result note
  note: footnote
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text: {slot: headline, box: [78, 105, 1080, 74], font: {family: "微软雅黑", size: 17, color: "#111111"}}
  - segmentation_map: {slot: segments, box: [120, 205, 1030, 320], style: {primary_fill: "#C00000", secondary_fill: "#F3D0D0", neutral_fill: "#F3F3F3"}}
  - text: {slot: conversion_note, box: [120, 540, 920, 46], font: {family: "微软雅黑", size: 15, color: "#C00000", bold: true}, optional: true}
  - text: {slot: note, box: [70, 620, 1100, 58], font: {family: "微软雅黑", size: 10, color: "#555555"}, optional: true}
```

---

## goal-ladder

```yaml
layout: goal-ladder
purpose: historical/current/target milestones
slots:
  title: page title
  milestones: list of {date, value, label}
  target_callout: key target statement
  note: optional note
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - milestone_line:
      slot: milestones
      box: [125, 190, 960, 290]
      style:
        node_fill: "#C00000"
        node_text_color: "#FFFFFF"
        line_color: "#C00000"
        value_font_size: 24
        date_font_size: 15
  - text:
      slot: target_callout
      box: [360, 520, 580, 56]
      font: {family: "微软雅黑", size: 22, color: "#C00000", bold: true}
      align: center
  - text:
      slot: note
      box: [70, 635, 1040, 40]
      font: {family: "微软雅黑", size: 12, color: "#111111"}
      optional: true
```

---

## pension-strategy-map

```yaml
layout: pension-strategy-map
purpose: pension finance expansion and service ecosystem map
slots:
  title: page title
  strategic_goal: central goal
  left_strategy: {title, branches}
  right_system: {title, branches}
  target_groups: optional customer groups
  workstreams: 4-6 workstreams
skeleton:
  - background: {color: "#FFFFFF"}
  - use: standard_title
  - text: {slot: strategic_goal, box: [320, 105, 640, 52], font: {family: "微软雅黑", size: 22, color: "#C00000", bold: true}, align: center}
  - strategy_tree: {slot: left_strategy, box: [65, 185, 520, 250], style: {root_fill: "#C00000", root_color: "#FFFFFF", branch_color: "#C00000", font_size: 13}}
  - strategy_tree: {slot: right_system, box: [695, 185, 520, 250], style: {root_fill: "#C00000", root_color: "#FFFFFF", branch_color: "#C00000", font_size: 13}}
  - label_row: {slot: target_groups, box: [120, 450, 1040, 42], style: {font_size: 14, color: "#111111", separator: " / "}, optional: true}
  - workstream_grid: {slot: workstreams, box: [90, 510, 1100, 115], columns: 3, card_style: {heading_color: "#C00000", body_font_size: 11, border: "#D9D9D9"}}
```

---

## showcase-grid

```yaml
layout: showcase-grid
purpose: card grid of tools or scenario cases; pick a variant
variants:
  tool-package: manuals, playbooks, cases, service packages with cover images
  scenario-case: scenario finance case portfolio with result highlight
slots:
  variant: tool-package | scenario-case
  logo: brand logo (tool-package)
  title: page title
  lead: key message (tool-package)
  strategy_claim: core strategy sentence (scenario-case)
  tools: 4-7 tools of {name, description, cover_image} (tool-package)
  cases: 4-8 case cards of {icon, title, body, result} (scenario-case)
  category_labels: optional labels (scenario-case)
```

### variant: tool-package

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text: {slot: lead, box: [72, 95, 1100, 60], font: {family: "微软雅黑", size: 16, color: "#111111"}, highlight_color: "#C00000"}
  - tool_grid: {slot: tools, box: [70, 175, 1120, 420], columns: 3, card_style: {cover_box_height: 120, border: "#D9D9D9", title_color: "#C00000"}}
```

### variant: scenario-case

```yaml
skeleton:
  - background: {color: "#FFFFFF"}
  - use: standard_title
  - text: {slot: strategy_claim, box: [80, 95, 1080, 48], font: {family: "微软雅黑", size: 16, color: "#C00000", bold: true}}
  - case_grid: {slot: cases, box: [60, 160, 1160, 445], columns: 4, card_style: {title_fill: "#C00000", title_color: "#FFFFFF", body_font_size: 11, result_color: "#C00000", border: "#D9D9D9"}}
  - label_row: {slot: category_labels, box: [80, 620, 1100, 32], style: {font_size: 13, color: "#666666", separator: " | "}, optional: true}
```

---

## screenshot-system-dashboard

```yaml
layout: screenshot-system-dashboard
purpose: digital system explanation with screenshots and feature blocks
slots:
  logo: brand logo
  title: page title
  lead: key message
  screenshots: 1-3 screenshots
  feature_blocks: 2-4 blocks of {title, body}
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text: {slot: lead, box: [70, 92, 1120, 42], font: {family: "微软雅黑", size: 16, color: "#111111"}, highlight_color: "#C00000"}
  - image_grid: {slot: screenshots, box: [28, 145, 760, 545], columns: 1, fit: contain, border: "#C00000"}
  - repeat: {slot: feature_blocks, positions: [[805,145,440,170], [805,335,440,170], [805,525,440,145]], item: {heading_font: {family: "微软雅黑", size: 17, color: "#C00000"}, body_font: {family: "微软雅黑", size: 13, color: "#111111"}, border_color: "#C00000"}}
```

---

## process-plus-poster

```yaml
layout: process-plus-poster
purpose: process or product strategy plus right-side poster/image
slots:
  title: page title
  process_title: short process heading
  process_blocks: 2-4 blocks of {label, body}
  poster_image: image asset
  logo: brand logo
skeleton:
  - background: {color: "#FFFFFF"}
  - use: logo_top_right
  - use: standard_title
  - text:
      slot: process_title
      box: [390, 145, 360, 34]
      font: {family: "微软雅黑", size: 17, color: "#111111"}
      align: center
  - repeat:
      slot: process_blocks
      positions:
        - [90, 220, 365, 190]
        - [515, 220, 365, 190]
        - [90, 470, 365, 145]
        - [515, 470, 365, 145]
      item:
        label_style: {fill: "#C00000", color: "#FFFFFF", radius: 18}
        body_font: {family: "微软雅黑", size: 14, color: "#111111"}
        border_color: "#D9D9D9"
  - image:
      slot: poster_image
      box: [890, 126, 333, 562]
      fit: contain
```

---

## thanks-simple

```yaml
layout: thanks-simple
purpose: final thank-you page
slots:
  thanks_text: usually "谢谢观看"
  logo: optional logo
skeleton:
  - background: {color: "#FFFFFF"}
  - image:
      slot: logo
      box: [515, 215, 250, 90]
      fit: contain
      optional: true
  - text:
      slot: thanks_text
      box: [0, 330, 1280, 70]
      font: {family: "微软雅黑", size: 30, color: "#111111"}
      align: center
```
