from dataclasses import replace
from math import inf

from runs.verifier_evaluate import evaluate_path, make_stages
from runs.verifier_premise import (LOCAL, SPEEDS, WORKSPACE, build_base, edf, frame_scores, manifest,
                                   prepare_seed, scenario_actions)
from runs.verifiers import (BoostedStumps, choose, conformal_radius, features, forecast_episode, observe,
                            predict_replay, predict_rule, replay_from_observation)


def witness():
    job = manifest(WORKSPACE / 'M10_v23/screen/production_manifest_6.jsonl')[LOCAL[0]]
    base = build_base(job, 'xr', SPEEDS[0])
    model, control, *_ = prepare_seed(base, job, 48000)
    return job, model, control


def test_verifier_inputs_exclude_future_and_exact_replay_reduces_to_m10():
    job, model, control = witness()
    t = model.traffic.cutover
    before = observe(control, t, 1)
    changed = replace(control, trace=(*control.trace[:t],
                      *((-1,) * len(control.trace[0]),) * (len(control.trace) - t)))
    after = observe(changed, t, 1)
    assert before == after
    assert all(packet.release < t for packet in before.released)
    assert before.scenario.channel is None
    assert replay_from_observation(before, control) == frame_scores(control, control.run(edf(1)))
    arm = scenario_actions(model.traffic, 'core', job['variant'])['timing', 'maintenance', 50, 'unordered']
    options = {'control': control.scenario.traffic, '0': arm['0']}
    prediction = predict_replay(before, options, 100, (2, 10))
    assert prediction['control'] == 0
    assert prediction == predict_replay(after, options, 100, (2, 10))


def test_rule_and_fifo_see_known_break_and_exact_deadline():
    _, model, control = witness()
    now = model.traffic.cutover
    obs = observe(control, now, 1)
    t = replace(model.traffic, forwarding_start=None, path_b=model.traffic.path_a)
    options = {'G1': t, 'G3': replace(t, generator='G3', downtime=300)}
    count = predict_rule(obs, options, 50, 'V0', inf)
    assert count['G1'] == 0
    assert count['G3'] >= 2
    fifo = predict_rule(obs, options, 50, 'V1', 0)
    assert fifo['G1'] == 0
    assert fifo['G3'] >= fifo['G1']


def test_recheck_and_signal_calibration():
    stages = {0: (None, {'0': None, '10': None, '20': None}, {'0': 5, '10': 0, '20': 2}),
              10: (None, {'10': None, '20': None}, {'10': 2, '20': 0}),
              20: (None, {'20': None}, {'20': 1})}
    action, covered, elapsed = evaluate_path(stages, lambda obs, choices, stats: stats, min)
    assert (action, covered, len(elapsed)) == ('20', True, 3)
    assert choose({'0': 2, '10': 0}, '0', radius=0.25, abstain=True) == ('10', True)
    assert choose({'0': 2, '10': 0}, '0', radius=inf, abstain=True) == ('0', False)
    residuals = [[0, n] for n in range(5)]
    assert conformal_radius(residuals, 0.8) == 4
    assert conformal_radius(residuals, 0.9) == inf


def test_boosting_uses_features_and_procedure_starts_before_hold():
    job, model, control = witness()
    options = scenario_actions(model.traffic, 'core', job['variant'])['procedure', 'immediate', 0, 'unordered']
    obs, choices = make_stages(model, control, options, 'procedure', 1)[0]
    assert obs.slot == model.traffic.cutover - choices['G4'].hold_slots
    assert all(packet.release < obs.slot for packet in obs.released)
    assert features(obs, choices['G1'], 100) != features(obs, choices['G6'], 100)
    fitted = BoostedStumps.fit([(0,), (0,), (1,), (1,)], [0, 0, 2, 2], (24, 0.3))
    assert abs(fitted.predict((0,))) < 0.01
    assert abs(fitted.predict((1,)) - 2) < 0.01


def test_recheck_burst_does_not_regenerate_past_releases():
    from p3m.sim import Episode

    _, model, control = witness()
    traffic = replace(control.scenario.traffic, competitor_profile='burst', competitor_burst=(1, 3, 140, 60, 0),
                      burst_scale=1)
    actual = Episode.build(replace(model, traffic=traffic), control.seed, trace=control.trace)
    slot = traffic.cutover + 20
    obs = observe(actual, slot, 1)
    replay = forecast_episode(obs, traffic, actual.trace, 42000, traffic.offered_stop)
    assert tuple(p for p in replay.packets if p.release < slot) == obs.released
    assert any(p.ue == 1 and p.release >= slot for p in replay.packets)
