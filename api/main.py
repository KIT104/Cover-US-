from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from analysis.chat_parser import parse_chat_message
from analysis.mock_analysis import run_mock_analysis

WEB_DIR = Path(__file__).resolve().parent.parent / "web"

app = FastAPI()
app.mount("/static", StaticFiles(directory=WEB_DIR), name="static")

class AnalysisRequest(BaseModel):
    location: str
    start_year: int
    end_year: int
    analysis_type: str

class AnalysisResponse(BaseModel):
    location: str
    period: str
    analysis_type: str
    average_ndvi: float
    trend: str
    summary: str

class ChatRequest(BaseModel):
    message: str

class ChatAnalysis(BaseModel):
    location: str
    period: str
    analysis_type: str
    metrics: Dict[str, Any]
    trend: str
    summary: str

class ChatResponse(BaseModel):
    reply: str
    disclaimer: str
    analysis: ChatAnalysis

@app.get("/")
def root():
    return {"message": "Satellite analysis API is running"}

@app.get("/ui")
def ui():
    return FileResponse(WEB_DIR / "index.html")

@app.post("/analyze", response_model=AnalysisResponse)
def analyze(request: AnalysisRequest):
    result = run_mock_analysis(
        location=request.location,
        start_year=request.start_year,
        end_year=request.end_year,
        analysis_type=request.analysis_type,
    )
    average_ndvi = float(result["metrics"].get("average_ndvi", 0.0))
    return AnalysisResponse(
        location=result["location"],
        period=result["period"],
        analysis_type=result["analysis_type"],
        average_ndvi=average_ndvi,
        trend=result["trend"],
        summary=result["summary"],
    )

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    parsed = parse_chat_message(request.message)
    result = run_mock_analysis(
        location=parsed["location"],
        start_year=parsed["start_year"],
        end_year=parsed["end_year"],
        analysis_type=parsed["analysis_type"],
    )
    location_label = result["location"] if result["location"] != "未指定" else "指定された地域"
    period_label = result["period"] if result["period"] != "未指定" else "指定された期間"
    reply = (
        f"{location_label}の{period_label}における{result['analysis_type']}分析のデモ結果です。{result['trend']}と推定されます。"
    )
    disclaimer = (
        "これはデモ用の仮分析結果です。実際の衛星データには基づいていません。"
    )
    return ChatResponse(
        reply=reply,
        disclaimer=disclaimer,
        analysis=ChatAnalysis(**result),
    )
