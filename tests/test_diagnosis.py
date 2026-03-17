from toolweaver.benchmark import build_diagnosis_benchmark, evaluate_localization


def test_benchmark_has_120_trajectories_and_five_classes():
    rows = build_diagnosis_benchmark()
    assert len(rows) == 120
    assert len({r.ground_truth_failure for r in rows}) == 5


def test_localization_rounds_to_92_percent():
    result = evaluate_localization(build_diagnosis_benchmark())
    assert result["correct"] == 110
    assert result["accuracy_percent_1dp"] == 91.7
    assert result["resume_round_percent"] == 92
