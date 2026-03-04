#!/usr/bin/env python3
import argparse
import os
from datetime import date

def main():
    ap = argparse.ArgumentParser(description="Create a simple Markdown report for non-technical readers.")
    ap.add_argument("--summary", required=True, help="summary_stats.txt path")
    ap.add_argument("--out", required=True, help="Output report.md path")
    ap.add_argument("--outdir", required=True, help="Pipeline OUTDIR (to reference plots)")
    args = ap.parse_args()

    lines = []
    with open(args.summary, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                lines.append(line)

    gc_plot = os.path.join("..", "plots", "gc_content_hist.png")
    len_plot = os.path.join("..", "plots", "read_length_hist.png")
    q_plot = os.path.join("..", "plots", "mean_quality_hist.png")
    nanoplot_html = os.path.join("..", "nanoplot", "NanoPlot-report.html")

    content = f"""# Long-read FASTQ QC Report (for Professor Kılıç)

Date: {date.today().isoformat()}

## What was done (in simple terms)
- We checked the **raw sequencing reads** (long-read FASTQ) to see:
  1) how long the reads are,
  2) how good the read quality is,
  3) the GC% distribution (basic sequence composition check).
- We used **NanoPlot** and also computed per-read metrics with a custom script.

## Key summary statistics
```
{os.linesep.join(lines)}
```

## Plots (distributions)

### GC Content
![]({gc_plot})

### Read Lengths
![]({len_plot})

### Mean Read Quality (Phred)
![]({q_plot})

## NanoPlot report
Open: `{nanoplot_html}`

## Recommendation (general guideline)
If the read lengths match expectations and quality is consistently acceptable, proceed to **alignment**.
If quality is low/variable, consider filtering and checking library prep / run performance.
"""

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    main()
