from typing import Dict


def calculate_ndvi(red: float, nir: float) -> float:
    if nir + red == 0:
        return 0.0
    ndvi = (nir - red) / (nir + red)
    return round(ndvi, 3)


def interpret_ndvi(ndvi: float) -> str:
    if ndvi < 0:
        return "水域・雲・人工物などの可能性があります"
    if ndvi < 0.2:
        return "植生は少ない傾向です"
    if ndvi < 0.5:
        return "中程度の植生が見られます"
    return "比較的活発な植生が見られます"


def run_sample_ndvi_analysis() -> Dict[str, object]:
    red = 0.18
    nir = 0.52
    ndvi = calculate_ndvi(red, nir)
    interpretation = interpret_ndvi(ndvi)
    return {
        "red_band": red,
        "nir_band": nir,
        "ndvi": ndvi,
        "interpretation": interpretation,
    }
