# GovTenderChain — Collusion Screening Agent
# Runs statistical screens on bid history to detect cartel behaviour

import numpy as np
from collections import Counter
from scipy.stats import chisquare


def coefficient_of_variation(bids: list) -> dict:
    """CV screen — flags suspiciously tight bid clusters."""
    if len(bids) < 2:
        return {"score": None, "flagged": False, "reason": "Insufficient bids"}
    mean = np.mean(bids)
    std = np.std(bids)
    cv = std / mean if mean != 0 else None
    return {
        "score": round(cv, 4) if cv else None,
        "flagged": cv is not None and cv < 0.05,
        "reason": "Bids are suspiciously clustered — possible coordination" if cv and cv < 0.05 else "Normal spread"
    }


def relative_distance_test(bids: list) -> dict:
    """RD screen — flags winner anomalously far below losing cluster."""
    if len(bids) < 3:
        return {"score": None, "flagged": False, "reason": "Insufficient bids"}
    sorted_bids = sorted(bids)
    winner = sorted_bids[0]
    losers = sorted_bids[1:]
    std_losers = np.std(losers)
    if std_losers == 0:
        return {"score": None, "flagged": False, "reason": "All losing bids identical"}
    rd = (losers[0] - winner) / std_losers
    return {
        "score": round(rd, 4),
        "flagged": rd > 2.0,
        "reason": "Winner bid anomalously far below losing cluster" if rd > 2.0 else "Normal distance"
    }


def benfords_law_screen(bids: list) -> dict:
    """Benford screen — fabricated cover bids deviate from natural digit distribution."""
    if len(bids) < 10:
        return {"score": None, "flagged": False, "reason": "Insufficient data for Benford analysis"}
    first_digits = [int(str(int(b))[0]) for b in bids if b > 0]
    observed = [first_digits.count(d) for d in range(1, 10)]
    expected = [len(first_digits) * np.log10(1 + 1/d) for d in range(1, 10)]
    chi2, p_value = chisquare(observed, expected)
    return {
        "score": round(chi2, 4),
        "p_value": round(p_value, 4),
        "flagged": chi2 > 15.51,
        "reason": "Digit distribution deviates from Benford's Law — possible fabricated bids" if chi2 > 15.51 else "Normal digit distribution"
    }


def winner_entropy(winner_ids: list) -> dict:
    """Entropy screen — low entropy signals winner rotation cartel."""
    if len(winner_ids) < 5:
        return {"score": None, "flagged": False, "reason": "Insufficient tender history"}
    counts = Counter(winner_ids)
    total = len(winner_ids)
    probabilities = [c / total for c in counts.values()]
    entropy = -sum(p * np.log2(p) for p in probabilities if p > 0)
    return {
        "score": round(entropy, 4),
        "flagged": entropy < 1.5,
        "reason": "Low entropy — few bidders dominating wins, possible rotation cartel" if entropy < 1.5 else "Normal winner distribution"
    }


def hhi_concentration(winner_ids: list) -> dict:
    """HHI screen — flags market dominated by few bidders."""
    if len(winner_ids) < 3:
        return {"score": None, "flagged": False, "reason": "Insufficient data"}
    counts = Counter(winner_ids)
    total = len(winner_ids)
    hhi = sum((c / total) ** 2 for c in counts.values())
    return {
        "score": round(hhi, 4),
        "flagged": hhi > 0.25,
        "reason": "High market concentration — possible bid rigging" if hhi > 0.25 else "Normal market distribution"
    }


def composite_risk_score(screen_results: dict) -> float:
    """Weighted composite risk score R in [0,1]. Threshold 0.7 triggers escalation."""
    weights = {
        "cv": 0.20,
        "rd": 0.25,
        "benford": 0.15,
        "entropy": 0.25,
        "hhi": 0.15
    }
    score = 0.0
    score += weights["cv"] * (1.0 if screen_results["cv"]["flagged"] else 0.0)
    score += weights["rd"] * (1.0 if screen_results["rd"]["flagged"] else 0.0)
    score += weights["benford"] * (1.0 if screen_results["benford"]["flagged"] else 0.0)
    score += weights["entropy"] * (1.0 if screen_results["entropy"]["flagged"] else 0.0)
    score += weights["hhi"] * (1.0 if screen_results["hhi"]["flagged"] else 0.0)
    return round(score, 4)


def run_all_screens(bids: list, winner_ids: list) -> dict:
    """Run all screens and return full results with composite risk score."""
    results = {
        "cv": coefficient_of_variation(bids),
        "rd": relative_distance_test(bids),
        "benford": benfords_law_screen(bids),
        "entropy": winner_entropy(winner_ids),
        "hhi": hhi_concentration(winner_ids)
    }
    results["composite_risk_score"] = composite_risk_score(results)
    results["escalate_to_auditor"] = results["composite_risk_score"] >= 0.70
    return results