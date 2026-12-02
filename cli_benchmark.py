"""
cli_benchmark.py — CLI interface and benchmarking module (Yaroslav's branch).

Provides:
1. A clean command-line interface (CLI) to load/generate mazes, run the
   shortest-path solver, and display results.
2. Benchmarking utilities to evaluate solver runtime across maze sizes up to 10^4.

NOTE: Current implementation is a mock scaffold for project setup and
interim demonstration.
"""

from __future__ import annotations

import argparse
from typing import Any

from generator import generate_maze
from parser import load_csv, to_text
from pathfinder import find_shortest_path
from visualization import render_unicode


def run_benchmarks(sizes: list[tuple[int, int]] | None = None) -> list[dict[str, Any]]:
    """
    [MOCK] Run shortest-path speed benchmarks across different maze dimensions.

    Args:
        sizes: Optional list of (rows, cols) tuples to benchmark.

    Returns:
        List of dictionaries with mock timing and path statistics.

    TODO (Yaroslav):
        - Replace mock timings with real `time.perf_counter()` measurements.
        - Add memory usage tracking (`tracemalloc`) and multiple trials per size.
        - Export benchmark results to CSV/JSON for the final report.
    """
    if sizes is None:
        sizes = [(10, 10), (50, 50), (100, 100), (500, 500), (1000, 1000)]

    mock_data = {
        (10, 10): (0.04, 18),
        (50, 50): (0.42, 112),
        (100, 100): (1.65, 246),
        (500, 500): (42.80, 1340),
        (1000, 1000): (178.50, 2890),
    }

    results: list[dict[str, Any]] = []
    for rows, cols in sizes:
        time_ms, path_len = mock_data.get(
            (rows, cols),
            (round(rows * cols * 0.00018, 2), rows + cols),
        )
        results.append(
            {
                "size": f"{rows}x{cols}",
                "cells": rows * cols,
                "time_ms": time_ms,
                "path_length": path_len,
                "algorithm": "BFS (mock)",
            }
        )
    return results


def format_benchmark_table(results: list[dict[str, Any]]) -> str:
    """Format benchmark results into a readable CLI table."""
    header = f"{'Size':<12} | {'Cells':>10} | {'Time (ms)':>10} | {'Path Len':>8} | {'Algorithm'}"
    sep = "-" * len(header)
    rows = [header, sep]
    for item in results:
        rows.append(
            f"{item['size']:<12} | {item['cells']:>10,} | {item['time_ms']:>10.2f} | "
            f"{item['path_length']:>8} | {item['algorithm']}"
        )
    return "\n".join(rows)


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    cli = argparse.ArgumentParser(
        prog="maze-solver",
        description="UCU Discrete Math — Maze Shortest Path CLI (Mock)",
    )
    cli.add_argument("--input", "-i", type=str, help="Path to input .csv maze file")
    cli.add_argument("--generate", "-g", action="store_true", help="Use mock generated maze")
    cli.add_argument("--benchmark", "-b", action="store_true", help="Run mock speed benchmarks")
    cli.add_argument("--unicode", "-u", action="store_true", help="Render output using Unicode blocks")
    return cli


def run_cli(argv: list[str] | None = None) -> str:
    """
    [MOCK] Execute the CLI command and return the formatted output string.

    TODO (Yaroslav):
        - Add rich colors / progress spinners for a polished CLI UI.
        - Support writing the output path [(a, b), ...] or -1 to stdout/file.
    """
    args = build_parser().parse_args(argv)
    output_parts: list[str] = []

    if args.benchmark:
        results = run_benchmarks()
        output_parts.append("=== Benchmark Results (Mock) ===")
        output_parts.append(format_benchmark_table(results))

    if args.input:
        grid, start, end = load_csv(args.input)
        path = find_shortest_path(grid, start, end)
        output_parts.append(f"=== Loaded Maze: {args.input} ===")
        output_parts.append(render_unicode(grid, path) if args.unicode else to_text(grid, path))
        output_parts.append(f"Output: {path}")
    elif args.generate or not args.benchmark:
        grid = generate_maze()
        path = find_shortest_path(grid)
        output_parts.append("=== Generated Maze (Mock) ===")
        output_parts.append(render_unicode(grid, path) if args.unicode else to_text(grid, path))
        output_parts.append(f"Output: {path}")

    return "\n\n".join(output_parts)


if __name__ == "__main__":
    print(run_cli())
