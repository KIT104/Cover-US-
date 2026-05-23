import re
from typing import Dict, Optional

CITY_KEYWORDS = [
    ("八王子市", ["八王子市", "八王子"]),
    ("東京都", ["東京都"]),
    ("東京", ["東京"]),
    ("大阪", ["大阪"]),
    ("札幌", ["札幌"]),
    ("福岡", ["福岡"]),
    ("横浜", ["横浜"]),
    ("名古屋", ["名古屋"]),
    ("仙台", ["仙台"]),
    ("広島", ["広島"]),
    ("京都", ["京都"]),
    ("神戸", ["神戸"]),
]

ANALYSIS_KEYWORDS = [
    ("NDVI", ["植生", "ndvi"]),
    ("NDWI", ["水域", "水", "洪水"]),
    ("Urban Change", ["都市化", "市街地", "建物", "開発"]),
    ("Land Cover", ["土地利用", "土地被覆"]),
    ("Disaster Impact", ["災害", "被害"]),
    ("Snow Cover", ["雪"]),
]


def parse_chat_message(message: str) -> Dict[str, Optional[object]]:
    normalized = message.lower()
    location = "未指定"
    for candidate, keywords in CITY_KEYWORDS:
        if any(keyword in normalized for keyword in keywords):
            location = candidate
            break

    years = re.findall(r"\b(?:19|20)\d{2}\b", message)
    start_year: Optional[int] = None
    end_year: Optional[int] = None
    if len(years) >= 2:
        start_year = int(years[0])
        end_year = int(years[1])
    elif len(years) == 1:
        start_year = end_year = int(years[0])

    analysis_type = "General Satellite Analysis"
    for candidate, keywords in ANALYSIS_KEYWORDS:
        if any(keyword in normalized for keyword in keywords):
            analysis_type = candidate
            break

    period = f"{start_year}-{end_year}" if start_year is not None else "未指定"
    return {
        "location": location,
        "start_year": start_year,
        "end_year": end_year,
        "analysis_type": analysis_type,
        "period": period,
    }
