import pandas as pd
import pytest

from experiments.analyze_step5 import validate_paired_runs


def _runs():
    rows = [
        {
            "agent": "joint", "mate": "follower", "nu": 0.3, "seed": 0,
            "steps": 12, "type_correct": 1, "map_type": "follower",
            "pos_err": 0.0, "nu_mean": 0.28,
        },
        {
            "agent": "type_only", "mate": "follower", "nu": 0.3, "seed": 0,
            "steps": 15, "type_correct": 0, "map_type": "nearest",
            "pos_err": 1.0, "nu_mean": 0.0,
        },
    ]
    return pd.DataFrame(rows)


def test_paired_run_validation_is_independent_of_csv_row_order():
    step5 = _runs()
    step4 = _runs().iloc[::-1].reset_index(drop=True)

    validate_paired_runs(step5, step4)


def test_paired_run_validation_rejects_missing_episode_keys():
    step5 = _runs()
    step4 = _runs().iloc[:1]

    with pytest.raises(ValueError, match="different episode keys"):
        validate_paired_runs(step5, step4)


def test_paired_run_validation_rejects_metric_mismatch():
    step5 = _runs()
    step4 = _runs()
    step4.loc[0, "steps"] = 13

    with pytest.raises(ValueError, match="disagree on 'steps'"):
        validate_paired_runs(step5, step4)


def test_paired_run_validation_rejects_duplicate_episode_keys():
    step5 = pd.concat([_runs(), _runs().iloc[:1]], ignore_index=True)

    with pytest.raises(ValueError, match="duplicate episode keys"):
        validate_paired_runs(step5, _runs())


from experiments.analyze_step4 import paired_differences


def _step4_pairs():
    return pd.DataFrame([
        {"agent": "joint", "mate": "follower", "seed": 0, "steps": 12},
        {"agent": "joint", "mate": "nearest", "seed": 0, "steps": 8},
        {"agent": "type_only", "mate": "nearest", "seed": 0, "steps": 10},
        {"agent": "type_only", "mate": "follower", "seed": 0, "steps": 15},
    ])


def test_step4_pairing_matches_keys_not_row_order():
    frame = _step4_pairs()
    diffs = paired_differences(
        "type_only", "joint", frame.iloc[[2, 0, 3, 1]].reset_index(drop=True)
    )
    assert sorted(diffs.tolist()) == [2.0, 3.0]


def test_step4_pairing_rejects_missing_episode_key():
    frame = _step4_pairs()
    frame = frame[~((frame.agent == "type_only") & (frame.mate == "nearest"))]
    with pytest.raises(ValueError, match="unmatched keys"):
        paired_differences("type_only", "joint", frame)


def test_step4_pairing_rejects_duplicate_episode_key():
    frame = pd.concat([_step4_pairs(), _step4_pairs().iloc[[0]]], ignore_index=True)
    with pytest.raises(ValueError, match="duplicate paired episode keys"):
        paired_differences("joint", "type_only", frame)


def test_step4_pairing_rejects_null_episode_key():
    frame = _step4_pairs()
    frame.loc[0, "seed"] = None
    with pytest.raises(ValueError, match="null paired episode keys"):
        paired_differences("joint", "type_only", frame)
