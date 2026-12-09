"""AUC of causal mean DCI MCS, with exact one-half credit for tied pairs."""
from fractions import Fraction
import json

from guard_mcs import CONTRACTS, SYS2, WINDOWS, dataset


def auc_mean(rows, contract, window):
    accepted = []
    invalid = []
    unavailable = 0
    for row in rows:
        means = row["features"][window]
        if "mean_mcs" not in means:
            unavailable += 1
        elif row["decisions"][contract]["valid"]:
            accepted.append(means["mean_mcs"])
        else:
            invalid.append(means["mean_mcs"])
    wins = ties = losses = 0
    for a in accepted:
        for b in invalid:
            wins += a > b
            ties += a == b
            losses += a < b
    pairs = len(accepted) * len(invalid)
    assert wins+ties+losses == pairs
    result = Fraction(2*wins+ties,2*pairs) if pairs else None
    return {"available_valid": len(accepted), "available_invalid": len(invalid),
            "unavailable": unavailable, "wins": wins, "ties": ties, "losses": losses,
            "auc": float(result) if result is not None else None,
            "auc_exact": str(result)}


if __name__ == "__main__":
    data = {panel: dataset(SYS2/"native", panel) for panel in ("cal","heldout","shift")}
    print(json.dumps({panel: {name:{w:auc_mean(rows,name,w) for w in WINDOWS} for name,_ in CONTRACTS}
                      for panel,rows in data.items()}, indent=2))
