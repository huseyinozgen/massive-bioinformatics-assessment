#!/usr/bin/env python3
import argparse
import os
import pandas as pd
import matplotlib.pyplot as plt

def save_hist(series, title, xlabel, outpath, bins=60):
    plt.figure()
    plt.hist(series.dropna(), bins=bins)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(outpath, dpi=180)
    plt.close()

def main():
    ap = argparse.ArgumentParser(description="Plot distributions and write summary stats for per-read metrics.")
    ap.add_argument("--csv", required=True, help="Input CSV produced by compute_read_metrics.py")
    ap.add_argument("--outdir", required=True, help="Output directory (pipeline OUTDIR)")
    args = ap.parse_args()

    df = pd.read_csv(args.csv)
    df["gc_percent"] = pd.to_numeric(df["gc_percent"], errors="coerce")
    df["read_length"] = pd.to_numeric(df["read_length"], errors="coerce")
    df["mean_quality"] = pd.to_numeric(df["mean_quality"], errors="coerce")

    plots_dir = os.path.join(args.outdir, "plots")
    summary_dir = os.path.join(args.outdir, "summary")
    os.makedirs(plots_dir, exist_ok=True)
    os.makedirs(summary_dir, exist_ok=True)

    save_hist(df["gc_percent"], "GC Content Distribution", "GC (%)", os.path.join(plots_dir, "gc_content_hist.png"))
    save_hist(df["read_length"], "Read Length Distribution", "Read length (bp)", os.path.join(plots_dir, "read_length_hist.png"))
    save_hist(df["mean_quality"], "Mean Read Quality Distribution", "Mean Phred score", os.path.join(plots_dir, "mean_quality_hist.png"))

    def stats(name, s):
        s = s.dropna()
        return {
            "metric": name,
            "count": int(s.shape[0]),
            "mean": float(s.mean()) if s.shape[0] else float("nan"),
            "median": float(s.median()) if s.shape[0] else float("nan"),
            "min": float(s.min()) if s.shape[0] else float("nan"),
            "max": float(s.max()) if s.shape[0] else float("nan"),
        }

    summaries = [
        stats("GC_percent", df["gc_percent"]),
        stats("Read_length_bp", df["read_length"]),
        stats("Mean_quality_phred", df["mean_quality"]),
    ]

    for x in summaries:
        print(f"{x['metric']}: n={x['count']} mean={x['mean']:.3f} median={x['median']:.3f} min={x['min']:.3f} max={x['max']:.3f}")

    outpath = os.path.join(summary_dir, "summary_stats.txt")
    with open(outpath, "w", encoding="utf-8") as f:
        for x in summaries:
            f.write(f"{x['metric']}\tcount={x['count']}\tmean={x['mean']:.6f}\tmedian={x['median']:.6f}\tmin={x['min']:.6f}\tmax={x['max']:.6f}\n")

if __name__ == "__main__":
    main()
