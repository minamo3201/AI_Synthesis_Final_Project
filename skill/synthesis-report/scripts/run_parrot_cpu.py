#!/usr/bin/env python
"""Run Parrot's official CPU inference CLI with a wall-clock timeout and status record.

Compatible with the upstream Python 3.7 CPU environment. Run this script from
inside that environment; upstream model sources/configs remain untouched.
"""
import argparse
import hashlib
import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
REPO = ROOT / "models" / "Parrot"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def available_memory_gib():
    meminfo = Path("/proc/meminfo")
    if not meminfo.is_file():
        return None
    for line in meminfo.read_text(encoding="ascii").splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / (1024.0 * 1024.0)
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=REPO / "test_files" / "input_demo.txt")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--config", type=Path, default=REPO / "configs" / "config_inference_use_uspto.yaml")
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--minimum-free-gib", type=float, default=4.0)
    parser.add_argument("--stop-below-free-gib", type=float, default=2.0)
    parser.add_argument("--minimum-free-disk-gib", type=float, default=5.0)
    parser.add_argument("--acknowledge-unreviewed-chemistry", action="store_true")
    args = parser.parse_args()
    input_path = args.input.resolve()
    output = (ROOT / args.output).resolve() if not args.output.is_absolute() else args.output.resolve()
    config = args.config.resolve()
    for path, label in ((input_path, "input"), (output, "output"), (config, "config")):
        if os.path.commonpath([str(path), str(ROOT.resolve())]) != str(ROOT.resolve()):
            raise ValueError(label + " path must stay within the project or Parrot repository")
    if not input_path.is_file() or not config.is_file():
        raise FileNotFoundError("Parrot input/config not found")
    required_assets = [
        REPO / "dataset" / "source_dataset" / "USPTO_condition_final" / "USPTO_condition_alldata_idx.pkl",
        REPO / "outputs" / "Parrot_train_in_USPTO_Condition_enhance" / "pytorch_model.bin",
        REPO / "outputs" / "Parrot_train_in_USPTO_Condition_enhance" / "config.json",
        REPO / "outputs" / "Parrot_train_in_USPTO_Condition_enhance" / "vocab.txt",
    ]
    missing_assets = [str(path.relative_to(ROOT)) for path in required_assets if not path.is_file()]
    if missing_assets:
        raise FileNotFoundError("Required existing Parrot inference assets missing: " + ", ".join(missing_assets))
    if output.exists():
        raise FileExistsError("Refusing to overwrite " + str(output))
    output.parent.mkdir(parents=True, exist_ok=True)
    status_path = output.with_name(output.stem + "_status.json")
    log_path = output.with_suffix(".log")
    if status_path.exists() or log_path.exists():
        raise FileExistsError("Refusing to overwrite existing Parrot status/log")
    lines = [line.strip() for line in input_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        raise ValueError("Input file contains no reaction SMILES")
    available_gib = available_memory_gib()
    if available_gib is not None and available_gib < args.minimum_free_gib:
        failure = {"status": "not_run_low_memory", "available_ram_gib": available_gib,
                   "minimum_free_gib": args.minimum_free_gib, "output": str(output.relative_to(ROOT))}
        status_path.write_text(json.dumps(failure, indent=2) + "\n", encoding="utf-8")
        raise SystemExit("Parrot CPU inference skipped: only {:.2f} GiB RAM available; minimum is {:.2f} GiB".format(available_gib, args.minimum_free_gib))
    disk_free_gib = shutil.disk_usage(str(output.parent)).free / float(1024 ** 3)
    if disk_free_gib < args.minimum_free_disk_gib:
        failure = {"status": "not_run_low_disk", "free_disk_gib": round(disk_free_gib, 2),
                   "minimum_free_disk_gib": args.minimum_free_disk_gib, "output": str(output.relative_to(ROOT))}
        status_path.write_text(json.dumps(failure, indent=2) + "\n", encoding="utf-8")
        raise SystemExit("Parrot CPU inference skipped: only {:.2f} GiB disk available".format(disk_free_gib))
    review_only_manifest = ROOT / "results" / "candidate_screening" / "condition_inputs_review_only.json"
    if input_path.resolve() == (ROOT / "results" / "candidate_screening" / "condition_inputs_review_only.txt").resolve():
        if not args.acknowledge_unreviewed_chemistry:
            raise ValueError("Candidate route reactions are unreviewed; use an independently reviewed input or explicitly acknowledge this exploratory run")
        if not review_only_manifest.is_file():
            raise FileNotFoundError("Review-only input provenance manifest missing")
    input_arg = os.path.relpath(str(input_path), str(REPO))
    output_arg = os.path.relpath(str(output), str(REPO))
    config_arg = os.path.relpath(str(config), str(REPO))
    cmd = [sys.executable, "-u", "inference.py", "--config_path", config_arg, "--input_path", input_arg,
           "--output_path", output_arg, "--num_workers", str(args.workers),
           "--inference_batch_size", str(args.batch_size), "--gpu", "-1"]
    environment = dict(__import__("os").environ)
    environment["CUDA_VISIBLE_DEVICES"] = ""
    status = {
        "status": "running", "input": str(input_path.relative_to(ROOT)), "input_sha256": sha256(input_path),
        "input_rows": len(lines), "config": str(config.relative_to(ROOT)), "config_sha256": sha256(config),
        "repository": "https://github.com/wangxr0526/Parrot", "branch": "master",
        "commit": "0fb2325567e21011589641544e32427c8244e2a9", "python": sys.version,
        "device": "CPU", "timeout_seconds": args.timeout, "command": cmd,
        "minimum_free_gib": args.minimum_free_gib, "stop_below_free_gib": args.stop_below_free_gib,
        "minimum_free_disk_gib": args.minimum_free_disk_gib, "free_disk_gib_before_run": round(disk_free_gib, 2),
        "available_ram_gib_before_run": available_gib,
        "output": str(output.relative_to(ROOT)), "log": str(log_path.relative_to(ROOT))
    }
    status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
    try:
        output_queue = queue.Queue()
        proc = subprocess.Popen(cmd, cwd=str(REPO), env=environment, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, universal_newlines=True, bufsize=1)
        def pump_output():
            for line in proc.stdout:
                output_queue.put(line)
            output_queue.put(None)
        reader = threading.Thread(target=pump_output)
        reader.daemon = True
        reader.start()
        timed_out = False
        stopped_low_memory = False
        start = time.time()
        next_resource_report = start + 15
        eof = False
        with log_path.open("w", encoding="utf-8") as log_handle:
            while not eof:
                try:
                    line = output_queue.get(timeout=1)
                    if line is None:
                        eof = True
                    else:
                        log_handle.write(line)
                        log_handle.flush()
                        sys.stdout.write(line)
                        sys.stdout.flush()
                except queue.Empty:
                    now = time.time()
                    if now >= next_resource_report and proc.poll() is None:
                        current_memory = available_memory_gib()
                        if current_memory is not None:
                            message = "[resource] MemAvailable={:.2f} GiB\n".format(current_memory)
                            log_handle.write(message)
                            log_handle.flush()
                            sys.stdout.write(message)
                            sys.stdout.flush()
                            if current_memory < args.stop_below_free_gib:
                                stopped_low_memory = True
                                proc.terminate()
                                try:
                                    proc.wait(timeout=10)
                                except subprocess.TimeoutExpired:
                                    proc.kill()
                                    proc.wait()
                                log_handle.write("Aborted to avoid memory exhaustion.\n")
                                log_handle.flush()
                        next_resource_report = now + 15
                    if proc.poll() is None and time.time() - start >= args.timeout:
                        timed_out = True
                        proc.terminate()
                        try:
                            proc.wait(timeout=10)
                        except subprocess.TimeoutExpired:
                            proc.kill()
                            proc.wait()
                        log_handle.write("\nWrapper timeout after {} seconds.\n".format(args.timeout))
                        log_handle.flush()
            reader.join(timeout=5)
        if stopped_low_memory:
            status.update({"status": "aborted_low_memory", "exit_code": None,
                           "elapsed_seconds": int(time.time() - start),
                           "available_ram_gib_at_abort": available_memory_gib()})
            status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(status, ensure_ascii=False))
            return 125
        if timed_out:
            status.update({"status": "timeout", "exit_code": None, "elapsed_seconds": int(time.time() - start)})
            status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(status, ensure_ascii=False))
            return 124
        return_code = proc.wait()
        if return_code != 0:
            status.update({"status": "failed", "exit_code": return_code, "elapsed_seconds": int(time.time() - start)})
            status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(status, ensure_ascii=False))
            return return_code
        if not output.is_file() or output.stat().st_size == 0:
            status.update({"status": "failed", "exit_code": 0, "reason": "missing or empty output CSV"})
            status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(status, ensure_ascii=False))
            return 2
        status.update({"status": "success", "exit_code": 0, "output_bytes": output.stat().st_size,
                       "output_sha256": sha256(output), "elapsed_seconds": int(time.time() - start)})
        status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(status, ensure_ascii=False))
        return 0
    except Exception as exc:
        status.update({"status": "failed", "reason": type(exc).__name__ + ": " + str(exc)})
        status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
        raise


if __name__ == "__main__":
    sys.exit(main())
