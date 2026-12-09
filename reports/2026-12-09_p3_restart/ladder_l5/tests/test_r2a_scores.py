"""Regression test for the one-seed bootstrap guard."""

from runs.r2a_score import ci95


def test_one_seed_never_constructs_an_inferential_interval():
    assert ci95([5]) == (None, None)
    assert ci95([1, 1, 1]) == (1, 1)
