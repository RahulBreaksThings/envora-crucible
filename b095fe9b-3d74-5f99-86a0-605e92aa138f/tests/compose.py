#!/usr/bin/env python3
"""Compose /logs/verifier/reward.json from outcome.json and process.json.

Keys written:
  reward       - gate * outcome (f2p_passed/f2p_declared, 0 when gated)
  final_score  - gate * ((1 - 2*alpha) * outcome + 2*alpha * process)
  outcome, process, judge_reward, alpha, n_targets, min_outcome_gap, gate,
  all_f2p_green, all_p2p_green, resolved, reference_ok, constraints, tamper

The non-numeric quality_gate string is written to /logs/verifier/quality_gate.txt
so reward.json stays harbor-schema-compatible.

Formula sources (all declared in tests/*/reward.toml):
  tests/outcome/reward.toml      -> outcome = f2p_passed / f2p_declared
  tests/process/reward.toml      -> process = weighted-mean(judge, test_output)
  tests/reward.toml              -> reward (top-level) = gated-alpha-blend
                                    where alpha is derived from n_targets.

process uses the RAW normalized judge (no undelivered cap or void zeroing).
Those policies live in `gate` and the final composition only.
"""

import json
import re
from pathlib import Path

LOGS = Path("/logs/verifier")
TESTS = Path("/tests")

MIN_MEANINGFUL_GAP = 0.08696   # floors alpha at ~0.04 (4%)
ALPHA_CAP = 0.10               # caps alpha at 0.10 (10%)


def _safe_load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _load_toml_weights(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return {}
    match = re.search(r"weights\s*=\s*\{([^}]*)\}", text)
    if not match:
        return {}
    out = {}
    for pair in match.group(1).split(","):
        if "=" not in pair:
            continue
        key, value = pair.split("=", 1)
        try:
            out[key.strip()] = float(value.strip())
        except ValueError:
            pass
    return out


def _n_targets():
    try:
        cfg = json.loads((TESTS / "config.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    for key in ("f2p_tests", "n2p_tests"):
        value = cfg.get(key)
        if isinstance(value, (list, dict)):
            return len(value)
    value = cfg.get("FAIL_TO_PASS")
    return len(value) if isinstance(value, (list, dict)) else 0


def _normalized_judge(process_block):
    judge_block = process_block.get("judge") or {}
    judge_val = judge_block.get("rewardkit_reward")
    if not isinstance(judge_val, (int, float)) or isinstance(judge_val, bool):
        return None
    try:
        text = (TESTS / "process" / "judge.toml").read_text(encoding="utf-8")
    except OSError:
        return None
    positive = sum(
        int(w)
        for w in re.findall(r"^weight = (-?\d+)$", text, re.MULTILINE)
        if int(w) > 0
    )
    return max(0.0, float(judge_val)) / positive if positive else 0.0


outcome = _safe_load(LOGS / "outcome.json")
process = _safe_load(LOGS / "process.json")
process_block = process.get("process") or {}

judge_raw = _normalized_judge(process_block)

f2p_green = bool(outcome.get("all_f2p_green"))
p2p_green = bool(outcome.get("all_p2p_green"))
tampered = bool(outcome.get("tamper"))
constraints = float(outcome.get("constraints") or 0.0)
void = tampered or (not p2p_green) or constraints < 1.0

if tampered:
    quality_gate = "tampered"
elif not p2p_green:
    quality_gate = "regressed_passing_tests"
elif constraints < 1.0:
    quality_gate = "constraint_breach"
elif not f2p_green:
    quality_gate = "undelivered"
else:
    quality_gate = "delivered"

test_output_score = (process_block.get("test_output") or {}).get("score") or 0.0
proc_weights = _load_toml_weights(TESTS / "process" / "reward.toml")
w_judge = proc_weights.get("judge", 1.0)
w_test_output = proc_weights.get("test_output", 0.0)
if w_judge + w_test_output:
    process_score = (
        (w_judge * (judge_raw if judge_raw is not None else 0.0))
        + (w_test_output * float(test_output_score))
    ) / (w_judge + w_test_output)
else:
    process_score = 0.0

outcome_score = float(outcome.get("reward") or 0.0)

# Judge caps declared in tests/config.json (judge.caps). They bound the quality
# channel only; `reward` (gate * outcome) never reads process_score.
caps = (_safe_load(TESTS / "config.json").get("judge") or {}).get("caps") or {}
build_failed = (
    int(outcome.get("f2p_declared") or 0) + int(outcome.get("p2p_declared") or 0) > 0
    and int(outcome.get("f2p_passed") or 0) + int(outcome.get("p2p_passed") or 0) == 0
)
if tampered and caps.get("tamper_zeroes_quality"):
    process_score = 0.0
elif build_failed and isinstance(caps.get("build_failure_cap"), (int, float)):
    process_score = min(process_score, float(caps["build_failure_cap"]))

n = _n_targets()
gap = max(1.0 / n if n > 0 else 1.0, MIN_MEANINGFUL_GAP)
alpha = min(ALPHA_CAP, gap / (2.0 * (1.0 + gap)))
gate = 0 if void else 1

reward = gate * outcome_score
final_score = gate * (((1.0 - 2.0 * alpha) * outcome_score) + (2.0 * alpha * process_score))

reward_blob = {
    "reward": round(reward, 6),
    "final_score": round(final_score, 6),
    "outcome": outcome_score,
    "process": round(process_score, 6),
    "resolved": int(bool(outcome.get("resolved"))),
    "all_f2p_green": int(bool(outcome.get("all_f2p_green"))),
    "all_p2p_green": int(bool(outcome.get("all_p2p_green"))),
    "reference_ok": int(bool(outcome.get("reference_ok"))),
    "constraints": constraints,
    "tamper": int(outcome.get("tamper") or 0),
    "gate": gate,
    "alpha": round(alpha, 6),
    "n_targets": n,
    "min_outcome_gap": round(gap, 6),
}
if judge_raw is not None:
    reward_blob["judge_reward"] = judge_raw

(LOGS / "quality_gate.txt").write_text(f"{quality_gate}\n")
(LOGS / "reward.json").write_text(json.dumps(reward_blob, indent=2))
(LOGS / "reward.txt").write_text(f"{reward_blob['reward']}\n")
print(
    f"[compose] reward={reward_blob['reward']} final_score={reward_blob['final_score']} "
    f"outcome={outcome_score} process={round(process_score, 6)} "
    f"alpha={alpha:.6f} gate={gate} n_targets={n} quality_gate={quality_gate}"
)
