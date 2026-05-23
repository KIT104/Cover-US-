from typing import Any, Dict, Optional

from analysis.ndvi_timeseries import run_sample_ndvi_timeseries_analysis


def run_mock_analysis(
    location: str,
    start_year: Optional[int],
    end_year: Optional[int],
    analysis_type: str,
) -> Dict[str, Any]:
    period = f"{start_year}-{end_year}" if start_year is not None else "未指定"
    analysis_type = analysis_type or "General Satellite Analysis"
    metrics: Dict[str, Any] = {}
    trend = ""
    summary = ""

    if analysis_type == "NDVI":
        ndvi_results = run_sample_ndvi_timeseries_analysis(start_year, end_year)
        metrics = {
            "series": ndvi_results["series"],
            "average_ndvi": ndvi_results["average_ndvi"],
            "trend": ndvi_results["trend"],
            "trend_label": ndvi_results["trend_label"],
            "interpretation": ndvi_results["interpretation"],
        }
        trend = ndvi_results["trend"]
        summary = (
            f"{location} の {period} におけるNDVIデモ時系列分析では、平均NDVIは{ndvi_results['average_ndvi']}で、全体として{('上昇傾向' if ndvi_results['trend'] == 'increasing' else '低下傾向' if ndvi_results['trend'] == 'decreasing' else '横ばい傾向')}です。"
        )
    elif analysis_type == "NDWI":
        metrics = {"water_index": 0.58}
        trend = "stable to slightly increasing"
        summary = (
            f"{location} の {period} における水域指数は安定しつつやや増加傾向です。"
        )
    elif analysis_type == "Urban Change":
        metrics = {"urban_change_rate": "2.8%"}
        trend = "slowly expanding"
        summary = (
            f"{location} の {period} では都市化が進行しており、都市部の拡大が見られます。"
        )
    elif analysis_type == "Land Cover":
        metrics = {"dominant_class": "Forest", "change_note": "森林が最も広い面積を占めています。"}
        trend = "minor variation"
        summary = (
            f"{location} の {period} では森林が優勢で、土地被覆の変化は比較的穏やかです。"
        )
    elif analysis_type == "Disaster Impact":
        metrics = {"impact_level": "Moderate", "affected_area_note": "約85 km²の影響が予測されます。"}
        trend = "moderate impact"
        summary = (
            f"{location} の {period} では災害の影響が中程度と推定されます。"
        )
    elif analysis_type == "Snow Cover":
        metrics = {"snow_cover_index": 0.31}
        trend = "seasonal fluctuation"
        summary = (
            f"{location} の {period} では雪被覆率が季節変動を示しています。"
        )
    else:
        metrics = {"general_score": 72}
        trend = "stable"
        summary = (
            f"{location} の {period} における衛星データ分析は、概ね安定した状態を示しています。"
        )

    return {
        "location": location,
        "period": period,
        "analysis_type": analysis_type,
        "metrics": metrics,
        "trend": trend,
        "summary": summary,
    }
