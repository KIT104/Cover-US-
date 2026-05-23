from typing import Dict, List, Optional

from analysis.ndvi_calculator import calculate_ndvi, interpret_ndvi


def get_sample_red_nir_timeseries(
    start_year: int | None,
    end_year: int | None,
) -> List[Dict[str, object]]:
    if start_year is None or end_year is None:
        start_year, end_year = 2020, 2024

    if end_year < start_year:
        start_year, end_year = end_year, start_year

    years = list(range(start_year, end_year + 1))
    series: List[Dict[str, object]] = []

    for index, year in enumerate(years):
        red = max(0.05, 0.20 - index * 0.01)
        nir = 0.48 + index * 0.01
        series.append({
            "year": year,
            "red_band": round(red, 2),
            "nir_band": round(nir, 2),
        })

    return series


def run_sample_ndvi_timeseries_analysis(
    start_year: int | None,
    end_year: int | None,
) -> Dict[str, object]:
    series = get_sample_red_nir_timeseries(start_year, end_year)
    ndvi_series: List[Dict[str, object]] = []

    for point in series:
        ndvi = calculate_ndvi(float(point["red_band"]), float(point["nir_band"]))
        ndvi_series.append({
            "year": point["year"],
            "red_band": point["red_band"],
            "nir_band": point["nir_band"],
            "ndvi": ndvi,
        })

    ndvi_values = [point["ndvi"] for point in ndvi_series]
    average_ndvi = round(sum(ndvi_values) / len(ndvi_values), 3) if ndvi_values else 0.0
    first_ndvi = ndvi_values[0] if ndvi_values else 0.0
    last_ndvi = ndvi_values[-1] if ndvi_values else 0.0
    diff = last_ndvi - first_ndvi

    if diff > 0.03:
        trend = "increasing"
        trend_label = "上昇傾向"
    elif diff < -0.03:
        trend = "decreasing"
        trend_label = "低下傾向"
    else:
        trend = "stable"
        trend_label = "横ばい傾向"

    interpretation = interpret_ndvi(average_ndvi)

    return {
        "series": ndvi_series,
        "average_ndvi": average_ndvi,
        "trend": trend,
        "trend_label": trend_label,
        "interpretation": interpretation,
    }
