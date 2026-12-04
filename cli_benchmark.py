"""CLI and benchmarks for the maze solver."""

import argparse

from generator import generate_maze
from parser import load_csv, to_text
from pathfinder import find_shortest_path
from visualization import render_unicode


def run_benchmarks(sizes=None):
    # TODO: fake numbers for now, need real time.perf_counter() measurements
    # TODO: run each size a few times and take the average, add tracemalloc for memory
    # TODO: save results to csv/json for the report
    if sizes is None:
        sizes = [(10, 10), (50, 50), (100, 100), (500, 500), (1000, 1000)]

    fake = {
        (10, 10): (0.04, 18),
        (50, 50): (0.42, 112),
        (100, 100): (1.65, 246),
        (500, 500): (42.80, 1340),
        (1000, 1000): (178.50, 2890),
    }

    results = []
    for rows, cols in sizes:
        # if we don't have a fake value, just guess from the number of cells
        time_ms, path_len = fake.get((rows, cols), (round(rows * cols * 0.00018, 2), rows + cols))
        results.append({
            "size": f"{rows}x{cols}",
            "cells": rows * cols,
            "time_ms": time_ms,
            "path_length": path_len,
            "algorithm": "BFS (mock)",
        })
    return results


def format_benchmark_table(results):
    header = f"{'Size':<12} | {'Cells':>10} | {'Time (ms)':>10} | {'Path Len':>8} | Algorithm"
    lines = [header, "-" * len(header)]
    for r in results:
        lines.append(
            f"{r['size']:<12} | {r['cells']:>10,} | {r['time_ms']:>10.2f} | "
            f"{r['path_length']:>8} | {r['algorithm']}"
        )
    return "\n".join(lines)


def build_parser():
    parser = argparse.ArgumentParser(prog="maze-solver", description="Shortest path in a maze")
    parser.add_argument("-i", "--input", help="path to the .csv maze")
    parser.add_argument("-g", "--generate", action="store_true", help="use a generated maze")
    parser.add_argument("-b", "--benchmark", action="store_true", help="run benchmarks")
    parser.add_argument("-u", "--unicode", action="store_true", help="draw with unicode blocks")
    return parser


def draw(grid, path, unicode):
    if unicode:
        return render_unicode(grid, path)
    return to_text(grid, path)


def run_cli(argv=None):
    # TODO: colors / spinner, would look nicer
    # TODO: option to save the path to a file
    args = build_parser().parse_args(argv)
    parts = []

    if args.benchmark:
        parts.append("=== Benchmark Results (Mock) ===")
        parts.append(format_benchmark_table(run_benchmarks()))

    if args.input:
        grid, start, end = load_csv(args.input)
        path = find_shortest_path(grid, start, end)
        parts.append(f"=== Loaded Maze: {args.input} ===")
        parts.append(draw(grid, path, args.unicode))
        parts.append(f"Output: {path}")
    elif args.generate or not args.benchmark:
        grid = generate_maze()
        path = find_shortest_path(grid)
        parts.append("=== Generated Maze (Mock) ===")
        parts.append(draw(grid, path, args.unicode))
        parts.append(f"Output: {path}")

    return "\n\n".join(parts)


if __name__ == "__main__":
    print(run_cli())
