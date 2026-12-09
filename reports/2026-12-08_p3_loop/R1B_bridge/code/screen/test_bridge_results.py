from bridge_results import baseline_frontier


def observed(protected, rival):
    return {"cutover_p_met": protected, "cutover_c_met": rival, "control_p_met": 10}


def test_incumbent_frontier_interpolates_at_same_rival_service():
    incumbents = {
        ("protected", "S0"): [observed(8, 6), observed(8, 6)],
        ("rivals", "S0w"): [observed(4, 10), observed(4, 10)],
    }
    result = baseline_frontier(incumbents, [observed(7, 8), observed(7, 8)])
    assert result["frontier_weight_0"] == 0.5
    assert result["frontier_baseline_p_met"] == 6
    assert result["matched_frontier_delta"] == 1
    assert result["frontier_base_loss"] == 4
    assert result["frontier_gain"] == result["frontier_ci_lo"] == 1
    assert result["frontier_relative_gain"] == 0.25
    assert result["frontier_dominates"]


def test_frontier_uses_all_feasible_points_when_rival_count_is_lower():
    incumbents = {
        ("common", "S0"): [observed(8, 7)],
        ("rivals", "S0w"): [observed(7, 10)],
    }
    result = baseline_frontier(incumbents, [observed(8, 6)])
    assert result["frontier_baseline_0"] == "common/S0"
    assert result["matched_frontier_delta"] == 0
    assert not result["frontier_dominates"]
