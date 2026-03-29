from toolweaver.benchmark import end_to_end_summary


def test_reported_macro_metrics():
    r = end_to_end_summary()
    assert r["base_task_success"] == 0.724
    assert r["targeted_task_success"] == 0.847
    assert r["recoverable_failure_recovery"] == 0.438
    assert r["attempt_budgets"] == [1, 3, 5]
