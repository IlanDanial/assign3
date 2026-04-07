import subprocess
import sys
import os
import time
import re

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


def run_benchmark(input_files):
    results = []
    for fpath in input_files:
        with open(fpath, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
        k = int(lines[0])
        string_len = len(lines[k + 1])

        proc = subprocess.run(
            [sys.executable, "src/hvlcs.py", fpath],
            capture_output=True, text=True
        )

        elapsed = 0.0
        for line in proc.stderr.strip().split('\n'):
            if line.startswith("Time:"):
                elapsed = float(line.split()[1].replace('s', ''))

        results.append((fpath, string_len, elapsed))
        print(f"{fpath}: n={string_len}, time={elapsed:.6f}s")

    return results


def plot_results(results, output_path="data/runtime_graph.png"):
    if not HAS_MPL:
        print("matplotlib not available, skipping graph generation")
        return

    sizes = [r[1] for r in results]
    times = [r[2] for r in results]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times, 'o-', linewidth=2, markersize=8, color='#2196F3')
    plt.xlabel('String Length (n)', fontsize=12)
    plt.ylabel('Runtime (seconds)', fontsize=12)
    plt.title('HVLCS Runtime vs String Length', fontsize=14)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    print(f"Graph saved to {output_path}")


def main():
    data_dir = "data"
    input_files = sorted(
        [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith('.in')]
    )

    if not input_files:
        print("No input files found in data/. Run generate_inputs.py first.")
        sys.exit(1)

    results = run_benchmark(input_files)
    plot_results(results)


if __name__ == '__main__':
    main()
