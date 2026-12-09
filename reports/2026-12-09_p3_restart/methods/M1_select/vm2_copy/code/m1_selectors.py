"""Train-only fit and inference for the fixed-radio M1 policies."""
from dataclasses import dataclass

import numpy as np

from m1_data import ELIGIBLE, FEATURES, MENU, PAIRS, PUB, RADIO, TRAIN, protected_and_rival

SMALL = ("a3_margin_db", "target_minus_serving_sinr_db")
FULL = FEATURES


@dataclass(frozen=True)
class Variant:
    name: str
    features: tuple
    parameter: int


# 19 variants in within-cell selection and five transfer variants.
RULE = tuple(Variant("rule", (f,), m) for f in
             ("a3_margin_db", "serving_sinr_db", "target_minus_serving_sinr_db") for m in (2, 3))
KNN = tuple(Variant("knn", fs, k) for fs in (SMALL, FULL) for k in (1, 3, 5))
RIDGE = tuple(Variant("ridge", fs, a) for fs in (SMALL, FULL) for a in (1, 10, 100))
GUARD = (Variant("guard", SMALL, 3),)
FAMILIES = {"rule": RULE, "knn": KNN, "ridge": RIDGE, "guard": GUARD}
TRANSFER = ("transfer_static", "transfer_knn", "transfer_shrink",
            "transfer_matched", "transfer_consensus")


def weights(cell, seeds):
    return np.array([protected_and_rival(cell, cell.episodes[s]) for s in seeds])


def rank(scores, options, preferred=None):
    """Protected frames first. An exact protected tie keeps the reference action."""
    options = np.asarray(options)
    values = scores[options]
    tied = options[np.isclose(values[:, 0], values[:, 0].max(), atol=1e-7, rtol=0)]
    if preferred in tied:
        return int(preferred)
    return int(tied[np.argmax(scores[tied, 1])])


def static(scores, options=PUB):
    return rank(scores.sum(axis=0), options)


def best_pair(scores):
    """Maximize hindsight episode choice on the fitting seeds, then freeze radio."""
    totals = []
    for pair in PAIRS:
        choices = [rank(row, MENU[pair]) for row in scores]
        totals.append(scores[np.arange(len(scores)), choices].sum(axis=0))
    i = rank(np.array(totals), range(len(PAIRS)))
    return PAIRS[i]


def features(cell, seeds, pair, columns):
    return np.array([[cell.episodes[s].features[pair][f] for f in columns]
                     for s in seeds], dtype=float)


def standardize(train, query):
    """Fit imputation and scaling on train only and keep observed missingness."""
    finite = np.isfinite(train)
    count = finite.sum(axis=0)
    means = np.where(finite, train, 0).sum(axis=0) / np.maximum(count, 1)
    centered = np.where(finite, train - means, 0)
    scale = np.sqrt((centered ** 2).sum(axis=0) / np.maximum(count, 1))
    numeric = scale > 1e-9
    missing = (count > 0) & (count < len(train))
    z_train = centered[:, numeric] / scale[numeric]
    q = np.where(np.isfinite(query), query - means, 0)
    z_query = q[numeric] / scale[numeric]
    return (np.column_stack((z_train, ~finite[:, missing])),
            np.r_[z_query, ~np.isfinite(query[missing])])


def predict(variant, train_x, query_x, train_y, menu, reference):
    """Return an option index using only training labels and the query's features."""
    reference_column = int(np.flatnonzero(menu == reference)[0])
    # Removing the common episode level leaves the W200 objective unchanged.
    regrets = train_y[:, menu] - train_y[:, menu[reference_column], None]
    if variant.name == "rule":
        known = np.isfinite(train_x[:, 0])
        if not np.isfinite(query_x[0]) or not known.any():
            return reference
        cutoff = np.median(train_x[known, 0])
        lower = known & (train_x[:, 0] <= cutoff)
        upper = known & (train_x[:, 0] > cutoff)
        if min(lower.sum(), upper.sum()) < variant.parameter:
            return reference
        subset = lower if query_x[0] <= cutoff else upper
        scores = regrets[subset].mean(axis=0)
    else:
        x, q = standardize(train_x, query_x)
        if variant.name in ("knn", "guard"):
            if not x.shape[1] or np.all(x == x[0]):
                if variant.name == "guard":
                    return int(menu[rank(regrets.mean(axis=0), range(len(menu)), reference_column)])
                return reference
            distances = ((x - q) ** 2).mean(axis=1)
            order = np.argsort(distances, kind="stable")[:variant.parameter]
            # Include all observations tied at the kth distance.
            neighbors = regrets[distances <= distances[order[-1]] + 1e-12]
            scores = neighbors.mean(axis=0)
            if variant.name == "guard":
                baseline = rank(regrets.mean(axis=0), range(len(menu)), reference_column)
                paired = neighbors[..., 0] - neighbors[:, baseline, None, 0]
                eligible = ((paired >= 0).all(axis=0) & ((paired > 0).sum(axis=0) >= 2))
                eligible[baseline] = True
                scores[~eligible, 0] = -np.inf
        else:
            mean = regrets.mean(axis=0)
            if not x.shape[1]:
                return reference
            xmean = x.mean(axis=0)
            x = x - xmean
            gram = x.T @ x + variant.parameter * np.eye(x.shape[1])
            coeff = np.linalg.solve(gram, x.T @ (regrets - mean).reshape(len(x), -1))
            scores = mean + ((q - xmean) @ coeff).reshape(mean.shape)
    return int(menu[rank(scores, range(len(menu)), reference_column)])


def fitted_pick(cell, fitting, query, variant, reference=None):
    y = weights(cell, fitting)
    if reference is None:
        reference = static(y)
    pair = RADIO[reference]
    x = features(cell, fitting, pair, variant.features)
    q = features(cell, (query,), pair, variant.features)[0]
    return predict(variant, x, q, y, MENU[pair], reference)


def tune_local(cell, fitting, families=FAMILIES):
    """Re-select T and its radio inside each inner fold."""
    variants = tuple(v for vs in families.values() for v in vs)
    columns = {v: i for i, v in enumerate(variants)}
    sums = np.zeros((len(variants), 2), dtype=np.int64)
    for validation in fitting:
        inner = tuple(s for s in fitting if s != validation)
        y = weights(cell, inner)
        t = static(y)
        pair = RADIO[t]
        truth = protected_and_rival(cell, cell.episodes[validation])
        vectors = {fs: (features(cell, inner, pair, fs),
                        features(cell, (validation,), pair, fs)[0])
                   for fs in {v.features for v in variants}}
        for i, variant in enumerate(variants):
            x, q = vectors[variant.features]
            action = predict(variant, x, q, y, MENU[pair], t)
            sums[i] += truth[action]
    best = {name: variants[rank(sums, [columns[v] for v in vs])] for name, vs in families.items()}
    return best, {v: sums[i].tolist() for i, v in enumerate(variants)}


def source_summaries(cells, held_seed):
    fitting = tuple(s for s in TRAIN if s != held_seed)
    return fitting, {name: weights(cell, fitting).mean(axis=0) for name, cell in cells.items()}


def local_transfer_scores(target, query, sources, close, fitting, distances, menu):
    pair = RADIO[menu[0]]
    x = np.concatenate([features(sources[name], fitting, pair, FULL) for name in close])
    q = features(target, (query,), pair, FULL)[0]
    x, q = standardize(x, q)
    cell_distances = np.repeat([distances[name] ** 2 for name in close], len(fitting))
    if x.shape[1]:
        mix = cell_distances + ((x - q) ** 2).mean(axis=1)
    else:
        mix = cell_distances
    k = min(5, len(mix))
    cutoff = np.partition(mix, k - 1)[k - 1]
    chosen = mix <= cutoff + 1e-12
    labels = np.concatenate([weights(sources[name], fitting)[:, menu] for name in close])
    return labels[chosen].mean(axis=0)


def transfer_prior(close, summaries, distances):
    return np.average([summaries[name] for name in close], axis=0,
                      weights=[1 / (1 + distances[name]) for name in close])


def transfer_choices(target, query, sources, fitting, summaries, distances):
    """Fix each variant's radio before asking for any target episode observation."""
    neighbors = sorted(sources, key=lambda name: (distances[name], name))
    means = np.array([summaries[name] for name in neighbors])
    global_scores = means.mean(axis=0)
    global_best = rank(global_scores, ELIGIBLE)
    nearest = rank(means[0], PUB)
    close = neighbors[:3]
    prior = transfer_prior(close, summaries, distances)
    reference = rank(prior, ELIGIBLE)
    menu = MENU[RADIO[reference]]
    predictions = local_transfer_scores(target, query, sources, close, fitting, distances, menu)
    adaptive = rank(dict_scores(predictions, menu, len(prior)), menu, reference)
    shrunk = rank(dict_scores((predictions + prior[menu]) / 2, menu, len(prior)), menu, reference)

    # Link speed and radio stress directly control the cost of transferring or staying.
    deployment_fields = ("bw", "rivals", "interruption")
    matched = [name for name in neighbors if all(sources[name].configuration[f] ==
               target.configuration[f] for f in deployment_fields)][:3]
    matched = matched or neighbors[:3]
    matched_prior = transfer_prior(matched, summaries, distances)
    matched_reference = rank(matched_prior, ELIGIBLE)
    matched_menu = MENU[RADIO[matched_reference]]
    matched_estimates = local_transfer_scores(
        target, query, sources, matched, fitting, distances, matched_menu)
    matched_scores = dict_scores((matched_prior[matched_menu] + matched_estimates) / 2,
                                 matched_menu, len(prior))
    matching = rank(matched_scores, matched_menu, matched_reference)

    # A local model can overrule the global policy only with evidence from two source cells.
    global_menu = MENU[RADIO[global_best]]
    estimate = local_transfer_scores(target, query, sources, close, fitting, distances, global_menu)
    eligible = (means[:, global_menu, 0] > means[:, global_best, None, 0]).sum(axis=0) >= 2
    eligible[global_menu == global_best] = True
    guarded = (estimate + global_scores[global_menu]) / 2
    consensus = rank(dict_scores(guarded, global_menu, len(prior)), global_menu[eligible], global_best)
    return ({"global": global_best, "nearest": nearest, "transfer_static": reference,
             "transfer_knn": adaptive, "transfer_shrink": shrunk,
             "transfer_matched": matching, "transfer_consensus": consensus},
            close, matched, {**{m: reference for m in TRANSFER[:3]},
                             "transfer_matched": matched_reference, "transfer_consensus": global_best})


def dict_scores(values, options, n):
    scores = np.zeros((n, 2))
    scores[options] = values
    return scores
