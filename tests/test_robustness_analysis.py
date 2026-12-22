import pandas as pd
import pytest

from experiments.analyze_robustness import (
    summarize_c,
    summarize_unseen_types,
    validate_dataset,
)


def tiny_frame():
    return pd.DataFrame([
        {"cond": "known", "mate": "m1", "agent": "oracle", "seed": 0,
         "steps": 10, "type_correct": 1, "map_type": "m1", "pos_err": 0.0, "nu_mean": float("nan")},
        {"cond": "known", "mate": "m1", "agent": "joint", "seed": 0,
         "steps": 12, "type_correct": 1, "map_type": "m1", "pos_err": 0.5, "nu_mean": 0.3},
        {"cond": "known", "mate": "m1", "agent": "type_only", "seed": 0,
         "steps": 16, "type_correct": 0, "map_type": "other", "pos_err": 1.0, "nu_mean": float("nan")},
        {"cond": "known", "mate": "m1", "agent": "percep_trust", "seed": 0,
         "steps": 14, "type_correct": 1, "map_type": "m1", "pos_err": 0.7, "nu_mean": float("nan")},
    ])


def expected(frame):
    return frame[["cond", "mate", "agent", "seed"]].copy()


def test_validation_accepts_complete_dataset_and_oracle_nan_noise():
    frame = tiny_frame()
    assert validate_dataset(frame, "C", ("cond", "mate", "agent", "seed"), expected(frame)) == 4


def test_validation_rejects_noise_estimate_for_non_estimating_agent():
    frame = tiny_frame()
    frame.loc[frame.agent == "type_only", "nu_mean"] = 0.1
    with pytest.raises(ValueError, match="agent that does not estimate noise"):
        validate_dataset(frame, "C", ("cond", "mate", "agent", "seed"), expected(frame))


def test_validation_rejects_duplicate_episode_keys():
    frame = pd.concat([tiny_frame(), tiny_frame().iloc[[0]]], ignore_index=True)
    with pytest.raises(ValueError, match="duplicate episode keys"):
        validate_dataset(frame, "C", ("cond", "mate", "agent", "seed"), expected(tiny_frame()))


def test_validation_rejects_missing_expected_episode():
    frame = tiny_frame().iloc[:-1]
    with pytest.raises(ValueError, match="episode keys do not match"):
        validate_dataset(frame, "C", ("cond", "mate", "agent", "seed"), expected(tiny_frame()))


def test_validation_rejects_invalid_metrics():
    frame = tiny_frame()
    frame.loc[1, "steps"] = 0
    with pytest.raises(ValueError, match="invalid episode step counts"):
        validate_dataset(frame, "C", ("cond", "mate", "agent", "seed"), expected(frame))


def test_c_summary_computes_condition_contrasts():
    _, differences = summarize_c(tiny_frame())
    assert differences.loc["known", "joint-oracle"] == 2
    assert differences.loc["known", "percep_trust-joint"] == 2
    assert differences.loc["known", "type_only-joint"] == 4


def test_unseen_type_summary_counts_joint_map_labels():
    frame = tiny_frame()
    extra = frame[frame.agent == "joint"].copy()
    extra["cond"] = "unseen_type"
    extra["mate"] = "yielding"
    extra["map_type"] = "nearest"
    result = summarize_unseen_types(extra)
    assert result.to_dict("records") == [
        {"mate": "yielding", "map_type": "nearest", "episodes": 1}
    ]

def test_b_item_count_comparisons_average_across_all_rho_values():
    from experiments.analyze_robustness import summarize_b

    rows = []
    values = {
        0.0: {"joint": 10, "joint_nomask": 12, "type_only": 15, "percep_trust": 13},
        0.2: {"joint": 14, "joint_nomask": 18, "type_only": 20, "percep_trust": 17},
    }
    for rho, agents in values.items():
        for agent, steps in agents.items():
            rows.append({"rho": rho, "n_items": 2, "agent": agent, "steps": steps})
    _, by_items_all_rho, by_items_at_rho_02 = summarize_b(pd.DataFrame(rows))

    all_rho = by_items_all_rho.set_index("agent")["mean_steps"]
    at_rho_02 = by_items_at_rho_02.set_index("agent")["mean_steps"]
    assert all_rho["joint"] == 12
    assert all_rho["type_only"] - all_rho["joint"] == 5.5
    assert all_rho["joint_nomask"] - all_rho["joint"] == 3
    assert at_rho_02["joint"] == 14
