#!/usr/bin/env python3
"""
Visual Validation — Pixel Comparison Wrapper
Thin wrapper around the main compare_visual.py script.
Provides a simpler interface for Gate 5 Layer 1 validation.

Usage:
    python pixel_compare.py --original ./components/original --replica ./components/replica
"""

import argparse
import json
import sys
from pathlib import Path

# Import from the main comparison engine
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "brand-extraction" / "scripts"))

try:
    from compare_visual import run_comparison, generate_side_by_side
except ImportError:
    # Fallback: run as standalone using PIL + pixelmatch directly
    try:
        from PIL import Image
        import pixelmatch
    except ImportError:
        print("Missing dependencies: pip install Pillow pixelmatch")
        sys.exit(1)

    def run_comparison(original_dir, replica_dir, output_dir):
        """Standalone comparison when main script is not importable."""
        output_dir.mkdir(parents=True, exist_ok=True)
        thresholds = {
            "nav": 0.85, "hero": 0.80, "button-set": 0.90,
            "card": 0.85, "footer": 0.80, "form": 0.85,
        }
        results = {"components": {}, "summary": {"compared": 0, "passed": 0, "failed": 0}}
        scores = []

        for orig in original_dir.glob("*.png"):
            replica = replica_dir / orig.name
            if not replica.exists():
                results["components"][orig.stem] = {"status": "MISSING"}
                continue

            o = Image.open(str(orig)).convert("RGBA")
            r = Image.open(str(replica)).convert("RGBA")
            if o.size != r.size:
                r = r.resize(o.size, Image.Resampling.LANCZOS)

            w, h = o.size
            diff_count = pixelmatch.pixelmatch(
                o.tobytes(), r.tobytes(), w, h, threshold=0.1, includeAA=False
            )
            sim = 1.0 - (diff_count / (w * h)) if (w * h) > 0 else 0
            threshold = thresholds.get(orig.stem, 0.85)
            passed = sim >= threshold

            results["components"][orig.stem] = {
                "status": "PASS" if passed else "FAIL",
                "similarity": round(sim, 4),
                "threshold": threshold,
            }
            results["summary"]["compared"] += 1
            results["summary"]["passed" if passed else "failed"] += 1
            scores.append(sim)

        results["summary"]["average_similarity"] = round(sum(scores) / len(scores), 4) if scores else 0
        return results


def main():
    parser = argparse.ArgumentParser(description="Gate 5 Layer 1 — Pixel Comparison")
    parser.add_argument("--original", required=True, help="Original component screenshots directory")
    parser.add_argument("--replica", required=True, help="Replica component screenshots directory")
    parser.add_argument("--output", default="./brand-output/comparison", help="Output directory")

    args = parser.parse_args()
    results = run_comparison(Path(args.original), Path(args.replica), Path(args.output))

    output_path = Path(args.output) / "pixel-comparison.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
