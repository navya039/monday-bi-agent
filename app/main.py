from fastapi import FastAPI
from app.risk_engine import work_order_risks
from app.analytics_engine import pipeline_analysis
from app.analytics_engine import generate_pipeline_summary
from app.monday_client import fetch_board_items
from pydantic import BaseModel

from app.data_cleaning import (
    convert_to_dataframe,
    clean_deals_data,
    clean_work_orders_data
)

app = FastAPI()

DEALS_BOARD_ID = 5026564289
WORK_BOARD_ID = 5026564164


@app.get("/")
def home():
    return {"message": "Monday BI Agent Running"}

@app.get("/pipeline")
def pipeline():

    deals_raw = fetch_board_items(DEALS_BOARD_ID)
    deals_df = convert_to_dataframe(deals_raw)
    deals_df = clean_deals_data(deals_df)

    pipeline_data = pipeline_analysis(deals_df)
    summary = generate_pipeline_summary(pipeline_data)

    return {
        "metrics": pipeline_data,
        "executive_summary": summary
    }




@app.get("/clean-data")
def clean_data():

    deals_raw = fetch_board_items(DEALS_BOARD_ID)
    work_raw = fetch_board_items(WORK_BOARD_ID)

    deals_df = convert_to_dataframe(deals_raw)
    work_df = convert_to_dataframe(work_raw)

    deals_df = clean_deals_data(deals_df)
    work_df = clean_work_orders_data(work_df)

    return {
    "deals_sample": deals_df.head(3).fillna("").to_dict(),
    "work_sample": work_df.head(3).fillna("").to_dict()
}
@app.get("/operational-risk")
def operational_risk():

    work_raw = fetch_board_items(WORK_BOARD_ID)
    work_df = convert_to_dataframe(work_raw)
    work_df = clean_work_orders_data(work_df)

    risks = work_order_risks(work_df)

    return {
        "risk_summary": risks if risks else ["No major operational risks detected."]
    }
@app.get("/leadership-update")
def leadership_update():

    deals_raw = fetch_board_items(DEALS_BOARD_ID)
    work_raw = fetch_board_items(WORK_BOARD_ID)

    deals_df = convert_to_dataframe(deals_raw)
    work_df = convert_to_dataframe(work_raw)

    deals_df = clean_deals_data(deals_df)
    work_df = clean_work_orders_data(work_df)

    pipeline_data = pipeline_analysis(deals_df)
    pipeline_summary = generate_pipeline_summary(pipeline_data)

    risks = work_order_risks(work_df)

    return {
        "pipeline_summary": pipeline_summary,
        "operational_risks": risks if risks else ["No major operational risks."],
        "note": "Data auto-generated from monday boards. Some records may contain missing fields."
    }
from fastapi import Request
class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
async def ask_question(body: QuestionRequest):

    question = body.question.lower()

    deals_raw = fetch_board_items(DEALS_BOARD_ID)
    work_raw = fetch_board_items(WORK_BOARD_ID)

    deals_df = convert_to_dataframe(deals_raw)
    work_df = convert_to_dataframe(work_raw)

    deals_df = clean_deals_data(deals_df)
    work_df = clean_work_orders_data(work_df)

    if "pipeline" in question:
        pipeline_data = pipeline_analysis(deals_df)
        summary = generate_pipeline_summary(pipeline_data)
        return {"response": summary}

    elif "risk" in question or "operational" in question:
        risks = work_order_risks(work_df)
        return {"response": risks}

    elif "leadership" in question or "update" in question:
        pipeline_data = pipeline_analysis(deals_df)
        summary = generate_pipeline_summary(pipeline_data)
        risks = work_order_risks(work_df)
        return {
            "response": {
                "pipeline_summary": summary,
                "operational_risks": risks
            }
        }

    else:
        return {
            "response": "I can help with pipeline analysis, operational risks, or leadership updates. Please clarify your request."
        }
