Subject: QC summary of your long-read sequencing data (FASTQ)

Dear Professor Kılıç,

I ran an initial quality control (QC) check on the long-read FASTQ file you shared. In simple terms, I looked at:
- How long the reads are (read length distribution)
- How good the reads are (mean quality score per read)
- Basic sequence composition (GC% distribution)

I used NanoPlot (a standard QC tool for long reads) and also computed these metrics for every individual read, then generated graphs and summary statistics (mean and median).

Where to find the results:
- NanoPlot interactive report: results/nanoplot/NanoPlot-report.html
- Per-read metrics table: results/metrics/read_metrics.csv
- Plots: results/plots/
- Summary stats + short report: results/summary/summary_stats.txt and results/report/report.md

Interpretation and next step:
If the read length distribution matches what the lab expected and the quality scores are consistently in an acceptable range, we can proceed to alignment. If quality is low or very broad, I recommend filtering/quality-thresholding first (or checking library prep / run performance).

Best regards,
[Your Name]
