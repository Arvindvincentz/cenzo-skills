---
name: cenzo-dataviz
description: Data visualisation for interfaces — choosing the chart by question, encoding accuracy (position > length > angle > area > colour), axes and baselines, series colour and accessibility, small multiples, sparklines, tables vs charts, dashboard layout, annotation, and the dark patterns of misleading charts. Use for any chart, metric tile, table, or dashboard.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-color-systems", "cenzo-typography", "cenzo-accessibility", "cenzo-layout-grid-spacing"]
---

# Data Visualisation

A chart is an argument about a number. The first question is never "which chart" but **"what comparison is being made"** — and whether a chart beats a sentence.

---

## 1. Chart by Question

| Question | Chart | Notes |
|---|---|---|
| How does it change over time? | line (continuous), bar (discrete periods) | ≤4 lines; more → small multiples |
| How do categories compare? | horizontal bar, sorted | sort by value, not alphabetically |
| What is the composition? | stacked bar (part-to-whole over time), 100% stacked | pie only for 2–3 slices |
| How is it distributed? | histogram, box plot, strip | never a pie |
| Is there a relationship? | scatter | add a trend line only if it's honest |
| Where is it concentrated? | heatmap, choropleth | needs a legend + normalisation note |
| What is the single number? | big number + delta + sparkline | context is mandatory |
| What is the flow? | Sankey | ≥5 nodes or don't bother |
| What is the hierarchy? | treemap, sunburst | rare; usually a table is better |

**Sentence test:** if the insight is one number with one comparison, write "Revenue is up 12% to £4.2M" instead of building a chart.

---

## 2. Encoding Accuracy (ranked)

```
position (common scale)  ▸  position (non-aligned)  ▸  length  ▸  angle/slope
▸  area  ▸  volume  ▸  colour (ordered)  ▸  colour (categorical)
```

- **Bars encode length from a zero baseline.** Truncating a bar axis is a lie; it makes small differences look enormous.
- **Lines may start non-zero** if clearly labelled — a line shows change, not magnitude.
- Area charts: the eye underestimates area differences; use them for shape, not comparison.
- 3D, perspective, and shadows distort — never for data.
- Bubble charts: scale by *area*, not radius (radius doubling quadruples area visually).

---

## 3. Axes, Gridlines, Baselines

- Gridlines: light, 1px, horizontal only for a vertical-value chart. Dash sparingly.
- Axis labels: 4–6 ticks; `10k`, `1.2M` abbreviations; never rotated 45° text — drop to fewer ticks or switch to a horizontal bar chart.
- **Zero line** visible and emphasised on any diverging chart (profit/loss, delta).
- Y-axis title only when the unit is not in the tick labels.
- Never double-axis two series with different units into one "bigger looks better" chart; use small multiples.
- Time axis: proportional spacing for continuous time, categorical for irregular periods (and say which).
- Annotate the data, not the chrome: direct labels on the last point of a line beat a legend.

---

## 4. Colour

- **≤7 series colours**; beyond that, aggregate into "Other" or use small multiples.
- Categorical palettes: distinguishable in greyscale (3:1 apart in lightness) and under deuteranopia.
- Ordered data: single-hue ramp (light → dark), 4–6 steps. Diverging: two hues from a neutral midpoint.
- **Never** red/green as the only encoding of good/bad; add position, icon, or label.
- Semantic colours are reserved: red = bad/negative, amber = warning, green = good. Don't reuse them for arbitrary series.
- Highlight by **muting everything else** rather than by adding a new colour.
- Charts need ≥3:1 contrast for lines and ≥3:1 for meaningful fills against background; text in the chart follows text contrast rules.

---

## 5. Legends, Tooltips, Interaction

- **Direct labelling** beats a legend. Legend only when direct labels are impossible.
- Legend order = series order = left-to-right reading order.
- Tooltips: title (series), value with unit, and the x value. Keep one tooltip, following the pointer, never 5 at once.
- Hover highlight: dim other series to ~30% opacity; keep the axis labels visible.
- Crosshair on time series; snap to the nearest point so values are exact.
- **Never make hover the only way to read a value** — provide a table view or accessible summary.
- Zoom/brush only when the data is dense enough to need it, and always show the reset.
- Animate a chart on first load only, ≤400ms, no motion under reduced motion; never animate on every refresh.

---

## 6. Tables (often better than charts)

- Use a table when the user needs **exact values** or **>4 attributes** per item.
- Numbers right-aligned, tabular numerals, consistent decimal places, units in the header.
- Sortable headers with a visible sort indicator; default sort stated.
- Sticky header + sticky first column (identifier) for long/wide tables.
- Row height from the density scale; zebra striping only if rows are very tall or wide (borders usually suffice).
- Density: ≤50px rows for scanning; 10–25 rows per page or virtualised.
- Empty, filtered-empty and error states designed (see interaction states).
- Accessibility: real `<table>` with `<th scope>`, `caption`, and sorted state exposed.

---

## 7. Dashboards

- **Layout by question, not by chart count.** Top: 3–5 KPI tiles (number + delta + sparkline). Then the main trend. Then breakdown.
- Every tile needs: **value, unit, comparison** (vs last period), and the time window. A number without a comparison is decoration.
- **One primary metric** per dashboard, visually dominant; the rest are supporting.
- Consistent time ranges across all charts, stated once and globally, or stated per chart.
- Filters at the top, applied state visible as chips, "Clear all" present.
- Load progressively: KPIs first, heavy charts after. Never block the whole view on the slowest query.
- Print/export path exists; a dashboard nobody can share is a local artefact.
- Mobile: one KPI per row, charts stack, horizontal scroll for wide time series is acceptable if the x-axis stays pinned.

---

## 8. Misleading Patterns (do not ship)

- Truncated bar axis; inverted axis; inconsistent intervals on a time axis.
- Dual axes implying correlation.
- Pie with >4 slices, or slices that don't sum to 100%.
- Area/radius scaling that overstates differences.
- Cherry-picked windows with no comparison; "up 300%" from 3 to 12.
- Cumulative charts presented as rates.
- Smoothing that hides variance without saying so.
- Missing "no data" state — a flat line where data is absent is a lie.
- Colour-only encoding of threshold states.
- Fake-precise decimals ("£4,217,338.42") on an estimate.

---

## 9. Data Viz Audit

1. Does the question justify a chart at all? Could a sentence do it?
2. Encoding ≥ length/position for comparison; bars from zero?
3. ≤7 series; sorted; direct labels over legends?
4. Axes: 4–6 ticks, zero visible, units stated, no rotation?
5. Colour: greyscale-distinguishable, colourblind-safe, semantic reserved, highlight by muting?
6. Every value readable without hover (table view / accessible summary present)?
7. Time window and comparison stated on every tile and chart?
8. Loading and no-data states designed (not a flat line)?
9. Table used where exact values matter; right-aligned tabular numerals?
10. Accessible: `<table>`/`role="img"` + text summary, keyboard-reachable data points?
11. Mobile: stacks, doesn't squeeze; axis labels legible?
12. No truncated baselines, dual axes, or cherry-picked windows?
