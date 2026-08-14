# Tool: draft_report
# LLM synthesises screening results into human-readable auditor report

import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])


def draft_auditor_report(screen_results: dict) -> str:
    """
    Takes statistical screen results and generates a structured
    anomaly report for the human auditor. Never recommends disqualification.
    """
    prompt = f"""
You are a procurement fraud analyst assistant. Based on the following statistical 
screening results for tender ID {screen_results.get('tender_id')}, write a structured 
anomaly report for a human auditor.

Screening Results:
- Bids analysed: {screen_results.get('bid_count')}
- CV Score: {screen_results['cv']['score']} — Flagged: {screen_results['cv']['flagged']} — {screen_results['cv']['reason']}
- RD Score: {screen_results['rd']['score']} — Flagged: {screen_results['rd']['flagged']} — {screen_results['rd']['reason']}
- Benford Chi2: {screen_results['benford']['score']} — Flagged: {screen_results['benford']['flagged']} — {screen_results['benford']['reason']}
- Winner Entropy: {screen_results['entropy']['score']} — Flagged: {screen_results['entropy']['flagged']} — {screen_results['entropy']['reason']}
- HHI Score: {screen_results['hhi']['score']} — Flagged: {screen_results['hhi']['flagged']} — {screen_results['hhi']['reason']}
- Composite Risk Score: {screen_results['composite_risk_score']} (threshold: 0.70)
- Escalation Recommended: {screen_results['escalate_to_auditor']}

Write a report with:
1. Summary of findings
2. Which screens were triggered and why they matter
3. Recommended action (monitor / investigate / escalate to vigilance)

Important: Never recommend automatic disqualification. A human auditor makes all final decisions.
"""
    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=800
    )
    return response.choices[0].message.content