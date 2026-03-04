# Case Study: Mini-Bioinformatics Pipeline & Reporting (Long-read FASTQ QC)

This folder contains a **reproducible Snakemake pipeline** that:
1) Runs a long-read QC tool (**NanoPlot**) on an input FASTQ  
2) Computes per-read metrics using a custom Python script:
   - GC content (%)
   - Read length
   - Mean read quality score (Phred)
3) Automatically generates visualizations (distributions) and summary statistics (mean, median)
4) Writes a short, non-technical report for **Professor Kılıç**

## 1) Quick start

### Option A — Conda (recommended)
```bash
conda env create -f environment.yml
conda activate longread-qc
snakemake --use-conda --cores 4 --config fastq=path/to/your_reads.fastq.gz
```

Outputs are written to `results/`.

### Option B — Docker
A `Dockerfile` is included. Build it and run Snakemake inside the container.

## 2) Key outputs
- `results/nanoplot/` : NanoPlot HTML + plots
- `results/metrics/read_metrics.csv` : per-read metrics
- `results/plots/` : distributions (PNG)
- `results/summary/summary_stats.txt` : mean/median stats
- `results/report/report.md` : simple report for Professor Kılıç

## 3) Email draft to Professor Kılıç
See: `docs/email_prof_kilic.md`

## 4) Notes
- Mean read quality is computed from FASTQ Phred scores (assumes Phred+33 encoding).
- The pipeline supports `.fastq` and `.fastq.gz`.
