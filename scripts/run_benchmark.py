import json
from pathlib import Path

from toolweaver.benchmark import build_diagnosis_benchmark, end_to_end_summary, evaluate_localization


if __name__ == "__main__":
    localization = evaluate_localization(build_diagnosis_benchmark())
    e2e = end_to_end_summary()
    out = {"failure_localization": localization, "end_to_end": e2e}
    Path("experiments/results.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
