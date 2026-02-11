import pandas as pd
from datetime import datetime


def get_current_quarter_dates():
    today = datetime.today()
    quarter = (today.month - 1) // 3 + 1

    if quarter == 1:
        start = datetime(today.year, 1, 1)
        end = datetime(today.year, 3, 31)
    elif quarter == 2:
        start = datetime(today.year, 4, 1)
        end = datetime(today.year, 6, 30)
    elif quarter == 3:
        start = datetime(today.year, 7, 1)
        end = datetime(today.year, 9, 30)
    else:
        start = datetime(today.year, 10, 1)
        end = datetime(today.year, 12, 31)

    return start, end


def pipeline_analysis(deals_df):

    start, end = get_current_quarter_dates()

    # Filter open deals
    open_deals = deals_df[deals_df["Deal Status"] == "Open"]

    # Filter by tentative close date within current quarter
    quarter_deals = open_deals[
        (open_deals["Tentative Close Date"] >= start) &
        (open_deals["Tentative Close Date"] <= end)
    ].copy()

    total_pipeline = quarter_deals["Masked Deal value"].fillna(0).sum()

    # Weighted forecast calculation
    if "Probability Numeric" in quarter_deals.columns:
        quarter_deals["Weighted Value"] = (
            quarter_deals["Masked Deal value"].fillna(0) *
            quarter_deals["Probability Numeric"].fillna(0)
        )
        weighted_pipeline = quarter_deals["Weighted Value"].sum()
    else:
        weighted_pipeline = 0

    # Sector breakdown
    sector_breakdown = (
        quarter_deals.groupby("Sector/service")["Masked Deal value"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )

    # Stage breakdown
    stage_breakdown = (
        quarter_deals["Deal Stage"]
        .value_counts()
        .to_dict()
    )

    return {
        "total_open_deals_this_quarter": int(len(quarter_deals)),
        "total_pipeline_value": float(total_pipeline),
        "weighted_forecast_value": float(weighted_pipeline),
        "sector_breakdown": sector_breakdown,
        "stage_breakdown": stage_breakdown
    }


def generate_pipeline_summary(pipeline_data):

    total = pipeline_data["total_pipeline_value"]
    weighted = pipeline_data["weighted_forecast_value"]
    open_deals = pipeline_data["total_open_deals_this_quarter"]
    sectors = pipeline_data["sector_breakdown"]
    stages = pipeline_data["stage_breakdown"]

    top_sector = max(sectors, key=sectors.get) if sectors else "N/A"

    # Format stage breakdown nicely
    stage_lines = "\n".join([f"   - {k}: {v}" for k, v in stages.items()])

    # Risk detection logic
    risk_note = ""
    if stages.get("E. Proposal/Commercials Sent", 0) > 15:
        risk_note = "High number of deals stuck in proposal stage."

    summary = f"""
Current Quarter Pipeline Overview:

• Open Deals: {open_deals}
• Total Pipeline Value: ₹{total:,.2f}
• Weighted Forecast (Probability Adjusted): ₹{weighted:,.2f}

Top Performing Sector: {top_sector}

Stage Distribution:
{stage_lines}

Risk Insight:
{risk_note if risk_note else "No immediate risk signals detected."}
"""

    return summary
