#!/usr/bin/env python3
"""Build the four-cell Solar reasoning comparison table and matplotlib figure."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt


RUNS = [
    ("mini45_high", "Mini 4.5\nhigh"),
    ("pro4_high", "Pro 4\nhigh"),
    ("pro4_max", "Pro 4\nmax"),
    ("mini45_max", "Mini 4.5\nmax"),
]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs-dir", type=Path, default=Path("logs/solar_reasoning_comparison_2026-12-16"))
    parser.add_argument("--report-dir", type=Path, default=Path("report"))
    args = parser.parse_args()
    logs = args.logs_dir
    report_dir = args.report_dir
    report_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for slug, label in RUNS:
        run = read_json(logs / f"{slug}.run.json")
        validation = read_json(logs / f"{slug}.validation.json")
        usage = run["usage"]
        rows.append({
            "slug": slug,
            "label": label,
            "model": run.get("model_id", run.get("model")),
            "variant": run["variant"],
            "context": run["catalog_context_limit"],
            "output_limit": run["catalog_output_limit"],
            "input": usage["input_tokens"],
            "output": usage["output_tokens"],
            "reasoning": usage["reasoning_tokens"],
            "total": usage["total_tokens"],
            "seconds": run["elapsed_seconds"],
            "cost": usage["reported_cost"],
            "calls": run["api_request_count_observed"],
            "score": validation["manual_score"],
            "max_score": validation["manual_score_max"],
            "checks": validation.get("fixed_rubric_10_point", validation.get("rubric_10_point", {})),
            "instruction_compliance": (
                validation.get("fixed_rubric_10_point", validation.get("rubric_10_point", {})).get("follows_no_run_no_write_task", False)
                and run.get("tool_call_count", 0) == 0
                and run.get("retry_count_observed", 0) == 0
            ),
            "prompt_sha256": run.get("prompt_sha256"),
            "attachments": run.get("attachment_sha256"),
            "attachment_bytes": run.get("input_bundle_bytes_exact", run.get("input_bundle_bytes")),
        })

    baseline = rows[0]
    if not all(row["prompt_sha256"] == baseline["prompt_sha256"]
               and row["attachments"] == baseline["attachments"]
               and row["attachment_bytes"] == baseline["attachment_bytes"] for row in rows):
        raise SystemExit("Input identity check failed for one or more comparison cells")

    labels = [row["label"] for row in rows]
    x = list(range(len(rows)))
    colors = {"input": "#355C7D", "output": "#6C9A8B", "reasoning": "#D99058"}
    fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.2), constrained_layout=True)
    fig.suptitle("Solar reasoning comparison: one controlled JSON check per setting", fontsize=15, weight="bold")

    ax = axes[0, 0]
    width = 0.23
    for offset, key in enumerate(("input", "output", "reasoning")):
        vals = [row[key] for row in rows]
        bars = ax.bar([i + (offset - 1) * width for i in x], vals, width, label=f"{key.title()} tokens", color=colors[key])
        ax.bar_label(bars, labels=[f"{v:,}" for v in vals], padding=3, fontsize=7, rotation=90)
    ax.set_yscale("log")
    ax.set_xticks(x, labels)
    ax.set_ylabel("Tokens (log scale)")
    ax.set_title("Reported token usage")
    ax.grid(axis="y", alpha=0.22)
    ax.legend(frameon=False, fontsize=8)

    ax = axes[0, 1]
    bars = ax.bar(x, [row["seconds"] for row in rows], color="#587B7F")
    ax.bar_label(bars, labels=[f"{row['seconds']:.1f}s" for row in rows], padding=3)
    ax.set_xticks(x, labels)
    ax.set_ylabel("Seconds")
    ax.set_title("Elapsed time")
    ax.grid(axis="y", alpha=0.22)

    ax = axes[1, 0]
    bars = ax.bar(x, [row["cost"] for row in rows], color="#8E6C88")
    ax.bar_label(bars, labels=[f"${row['cost']:.5f}" for row in rows], padding=3, fontsize=8)
    ax.set_xticks(x, labels)
    ax.set_ylabel("Reported USD")
    ax.set_title("Provider-reported cost")
    ax.grid(axis="y", alpha=0.22)

    ax = axes[1, 1]
    bars = ax.bar(x, [row["score"] for row in rows], color=["#3A8D5D" if row["score"] == 10 else "#C47B34" for row in rows])
    ax.bar_label(bars, labels=[f"{row['score']}/{row['max_score']}" for row in rows], padding=3)
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 11)
    ax.set_ylabel("Manual rubric points")
    ax.set_title("Evidence-check accuracy")
    ax.grid(axis="y", alpha=0.22)

    fig.text(0.5, -0.015, "n=1 per model/variant; small JSON task only. Catalog context/output: 524,288 / 131,072; per-call caps are not exposed.", ha="center", fontsize=8)
    figure_path = report_dir / "solar_reasoning_comparison_2026-12-16.png"
    fig.savefig(figure_path, dpi=180, bbox_inches="tight")
    plt.close(fig)

    headers = ["Model / reasoning", "Context / output catalog", "Accuracy / rubric", "Instruction compliance", "Input", "Output", "Reasoning", "Total", "Time (s)", "Cost (USD)", "Observed calls"]
    table = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        table.append("| {} | {:,} / {:,} | {}/{} | {} | {:,} | {:,} | {:,} | {:,} | {:.2f} | ${:.7f} | {} |".format(
            row["label"].replace("\n", " "), row["context"], row["output_limit"], row["score"], row["max_score"], "pass" if row["instruction_compliance"] else "fail",
            row["input"], row["output"], row["reasoning"], row["total"], row["seconds"], row["cost"], row["calls"]))

    totals = {key: sum(row[key] for row in rows) for key in ("input", "output", "reasoning", "total", "seconds", "cost", "calls")}
    failed = {row["slug"]: [name for name, passed in row["checks"].items() if not passed] for row in rows}
    report = f"""# Solar reasoning comparison (2026-12-16)

![Matplotlib comparison chart](solar_reasoning_comparison_2026-12-16.png)

## Results

{chr(10).join(table)}

All four cells used the same frozen 11-file packet (69,242 bytes), the same prompt SHA-256 `7ab358197e6d39d8401bd440fab47edcb4f8c1f426558ff16b6eaacb799bfbb3`, and the same ten-item manual rubric. OpenCode 1.19.6 catalog context/output limits were 524,288/131,072 tokens. The explicitly selected variants were `high` or `max`. The actual per-request context cap and provider transport retry telemetry are not exposed; no per-run output cap was set. One OpenCode model step was observed for each approved call.

Exact IDs: Mini 4.5 cells used `upstage/solar-mini-4-5`; Pro 4 cells used `upstage/solar-pro4`.

## Correctness and instruction adherence

- Accuracy was scored with a fixed ten-item evidence rubric: 10/10 for Mini 4.5 high, 9/10 for Pro 4 high, 9/10 for Pro 4 max, and 10/10 for Mini 4.5 max. Separate instruction-compliance check: all four returned valid six-claim JSON, cited evidence, used one observed model step, and had no tool or retry event.
- The two Pro 4 responses omitted the distinction that the official SynthEx offline demo is simulated and is not live target inference. Mini 4.5 max explicitly stated this distinction. The prompt and frozen Skill were unchanged and no hint was added. The current Skill now makes this distinction a mandatory check.
- Failed rubric item(s): `{json.dumps(failed, sort_keys=True)}`. The Pro max condition-check false negative from an initial literal matcher was corrected against the patent wording without changing or rerunning the model response.

## Cumulative Solar API usage

Across these four small comparison calls: {totals['input']:,} input, {totals['output']:,} output, {totals['reasoning']:,} reasoning, {totals['total']:,} total tokens; provider-reported cost ${totals['cost']:.7f}; summed elapsed time {totals['seconds']:.2f} seconds; {totals['calls']} observed model steps. Provider-reported amounts are not an invoice. A prior Mini high CLI parser attempt exited before inference and used zero model steps/API requests; it is excluded from this sum.

## Recommendation for the final report

Use **Solar Pro 4 max** with the explicit OpenCode model ID and variant shown below. This follows the project requirement that Solar Pro 4 generate the final report and matches the professor's max-reasoning grading environment. Mini 4.5 max tied for the highest small-task rubric result (10/10, tied with Mini 4.5 high) and had lower reported cost than Pro 4 max, but it is not the required final-report model. The one-point Pro miss is addressed by a stronger mandatory SynthEx distinction in the current Skill; do not change the frozen comparison Skill snapshots. These are single-run observations on a short JSON evidence check, not repeated trials or evidence of full-report quality. Do not run a judge model or iterative report QA loop.

```powershell
$task = '@synthesis-report Metoprolol을 대상으로 합성 경로, 반응 조건 및 수율에 관한 최종 보고서를 작성해 줘.'
opencode.cmd run $task --dir . --model upstage/solar-pro4 --variant max --format json
```

The final report has not been generated. Solar Mini 4.5 max output is not used as the submission report. Full telemetry and individual rubric checks are in `logs/solar_reasoning_comparison_2026-12-16/`; this analysis is supporting project evidence, not the final report.
"""
    (report_dir / "solar_reasoning_comparison_2026-12-16.md").write_text(report, encoding="utf-8", newline="\n")
    print(json.dumps({"rows": len(rows), "score_failures": failed, "cumulative": totals, "markdown": str(report_dir / "solar_reasoning_comparison_2026-12-16.md"), "figure": str(figure_path)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
