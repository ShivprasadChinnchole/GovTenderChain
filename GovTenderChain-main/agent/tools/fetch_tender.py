# Tool: fetch_tender
# Retrieves tender bid history from PostgreSQL for screening

import os
import psycopg2
from psycopg2.extras import RealDictCursor


def fetch_tender_bids(tender_id: int) -> dict:
    """
    Fetches all revealed bids and bidder history for a given tender.
    Returns bid amounts and historical winner list for screening.
    """
    conn = psycopg2.connect(os.environ["DATABASE_URL"])
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute("""
        SELECT bidder_address, revealed_amount
        FROM bid_reveals
        WHERE tender_id = %s AND revealed_amount IS NOT NULL
        ORDER BY revealed_amount ASC
    """, (tender_id,))
    bids = cursor.fetchall()

    cursor.execute("""
        SELECT winner_address
        FROM tenders
        WHERE department = (SELECT department FROM tenders WHERE id = %s)
        AND status = 'awarded'
        ORDER BY created_at DESC
        LIMIT 50
    """, (tender_id,))
    winners = cursor.fetchall()

    cursor.close()
    conn.close()

    return {
        "tender_id": tender_id,
        "bids": [float(b["revealed_amount"]) for b in bids],
        "bidder_addresses": [b["bidder_address"] for b in bids],
        "historical_winners": [w["winner_address"] for w in winners]
    }