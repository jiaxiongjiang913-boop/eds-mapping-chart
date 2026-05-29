---
name: eds-mapping-chart
description: >
  Generate Nature-journal-style donut pie charts for EDS, EPMA, or element mapping data.
  Trigger when the user provides element composition tables with Wt% and At% columns
  and wants a pie chart, donut chart, distribution chart, or element ratio visualization.
  Also trigger on Chinese terms: 元素分布图, 元素比例图, 能谱, 电子探针, 面扫, EDS, EPMA,
  Mapping, Wt%, At%, 质量百分比, 原子百分比, 饼状图, 环形图.
license: MIT
metadata:
  author: 波奇
  version: 1.0.0
---

# EDS/EPMA Element Distribution Chart

Generate Nature-style donut pie charts from EDS/EPMA/Mapping element composition data.

## Workflow

1. Parse the element names, Wt% values, and At% values from user input
2. Run `scripts/generate_chart.py` with the parsed data
3. Report the output file path to user

## Script usage

```
python scripts/generate_chart.py \
  --elements O Te Bi \
  --wt 21.69 29.22 49.09 \
  --at 74.51 12.58 12.91
```

### Parameters

| Flag | Required | Description |
|------|----------|-------------|
| `--elements` | yes | Element names (space-separated), order must match Wt% and At% |
| `--wt` | yes | Weight percent values |
| `--at` | yes | Atomic percent values |
| `--colors` | no | Custom hex colors, e.g. `#E64B35 #4DBBD5` |
| `--output` / `-o` | no | Output path (default: `~/Desktop/<title>_donut.png`) |
| `--title` / `-t` | no | Title used in filename (default: "Element_Distribution") |
| `--dpi` | no | Output resolution (default: 300) |

### Output

- Two side-by-side donut charts: Wt% (left) and At% (right)
- The two smallest wedges in each chart are offset outward by equal amounts
- Labels are placed outside the ring in black bold text, format: `X-XX.XX%`
- Colorblind-friendly Nature palette, 300 DPI, white background
- Saves to user Desktop by default

## Data format

User input typically looks like:

```
元素   Wt%   At%
O     21.69  74.51
Te    29.22  12.58
Bi    49.09  12.91
总量   100.00  100.00
```

Parse the element rows (skip the "total" row), extract element names, Wt%, and At% values preserving their original order, then pass them to the script.
