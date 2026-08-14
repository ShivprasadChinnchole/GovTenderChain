# Tool: run_stats
# Runs all statistical screens on fetched tender data

from agent.screener import run_all_screens


def run_statistical_screens(tender_data: dict) -> dict:
    """
    Accepts output from fetch_tender and runs all collusion screens.
    Returns full results including composite risk score.
    """
    bids = tender_data.get("bids", [])
    winners = tender_data.get("historical_winners", [])

    if not bids:
        return {"error": "No revealed bids found for this tender"}

    results = run_all_screens(bids, winners)
    results["tender_id"] = tender_data["tender_id"]
    results["bid_count"] = len(bids)
    results["bidder_addresses"] = tender_data.get("bidder_addresses", [])
    return results