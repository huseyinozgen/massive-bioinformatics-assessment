#!/usr/bin/env python3
import argparse
import gzip
import csv
from statistics import mean

def open_maybe_gz(path: str):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, "rt", encoding="utf-8", errors="replace")

def phred33_to_q(qual: str):
    return [ord(ch) - 33 for ch in qual.rstrip()]

def gc_percent(seq: str) -> float:
    seq = seq.strip().upper()
    if not seq:
        return 0.0
    gc = seq.count("G") + seq.count("C")
    return (gc / len(seq)) * 100.0

def main():
    ap = argparse.ArgumentParser(description="Compute per-read metrics from FASTQ (long reads).")
    ap.add_argument("--fastq", required=True, help="Input FASTQ (.fastq or .fastq.gz)")
    ap.add_argument("--out", required=True, help="Output CSV path")
    args = ap.parse_args()

    with open_maybe_gz(args.fastq) as fh, open(args.out, "w", newline="", encoding="utf-8") as out_fh:
        writer = csv.writer(out_fh)
        writer.writerow(["read_id", "gc_percent", "read_length", "mean_quality"])

        line_no = 0
        while True:
            header = fh.readline()
            if not header:
                break  # EOF
            seq = fh.readline()
            plus = fh.readline()
            qual = fh.readline()
            line_no += 4

            if not (seq and plus and qual):
                raise ValueError(f"Malformed FASTQ: unexpected EOF around line {line_no}")

            read_id = header.strip().split()[0].lstrip("@")
            seq_str = seq.strip()
            qual_str = qual.strip()

            if len(seq_str) != len(qual_str):
                mq = ""
            else:
                q_scores = phred33_to_q(qual_str)
                mq = round(mean(q_scores), 3) if q_scores else ""

            writer.writerow([read_id, round(gc_percent(seq_str), 3), len(seq_str), mq])

if __name__ == "__main__":
    main()
