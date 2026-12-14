"""Precise place labeling from GPS coordinates (Hail neighborhoods + worldwide fallback)."""
from __future__ import annotations

import math
from typing import Any

from backend.core import QUALITY

# Real-ish Hail district anchors (lat, lon). Used to name the nearest neighborhood.
HAIL_DISTRICTS: list[tuple[str, float, float]] = [
    ('وسط حائل', 27.5114, 41.7208),
    ('الزهرة', 27.5205, 41.6980),
    ('ضاحية الملك فهد', 27.5450, 41.7550),
    ('المنتزه', 27.5050, 41.6900),
    ('الخزامى', 27.5280, 41.7350),
    ('السمراء', 27.4900, 41.6800),
    ('النقرة', 27.5350, 41.6650),
    ('مطار حائل', 27.4379, 41.6863),
    ('الجامعة', 27.4800, 41.7400),
    ('الصناعية', 27.4700, 41.6500),
    ('الشفا', 27.4600, 41.7600),
    ('الورود', 27.5300, 41.7100),
    ('العزيزية', 27.4850, 41.7000),
    ('النهضة', 27.5150, 41.7500),
    ('الفيصلية', 27.5000, 41.7300),
    ('النسيم', 27.5450, 41.7200),
    ('المحطة', 27.4750, 41.6950),
    ('برزان', 27.5180, 41.7050),
    ('أجا', 27.5250, 41.6800),
    ('المطار', 27.4500, 41.7000),
]


def _haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlmb = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlmb / 2) ** 2
    return 2 * r * math.asin(min(1.0, math.sqrt(a)))


def in_hail_bounds(lat: float, lon: float, *, pad_deg: float = 0.02) -> bool:
    west, south, east, north = QUALITY['bounds']
    return (south - pad_deg) <= lat <= (north + pad_deg) and (
        west - pad_deg
    ) <= lon <= (east + pad_deg)


def nearest_hail_district(lat: float, lon: float) -> tuple[str | None, float | None]:
    """Return (district_name, distance_m) for the nearest Hail neighborhood."""
    best_name = None
    best_m = None
    for name, dlat, dlon in HAIL_DISTRICTS:
        dist = _haversine_m(lat, lon, dlat, dlon)
        if best_m is None or dist < best_m:
            best_m = dist
            best_name = name
    return best_name, best_m


def sector_label_precise(lat: float, lon: float) -> str:
    """Neighborhood-level label when inside/near Hail; otherwise a clear outside label."""
    if not in_hail_bounds(lat, lon, pad_deg=0.08):
        return 'خارج حدود حائل'
    name, dist_m = nearest_hail_district(lat, lon)
    if name and dist_m is not None and dist_m <= 8000:
        if dist_m <= 1200:
            return name
        return f'{name} (قريب)'
    # Fallback coarse quadrant inside bounds.
    west, south, east, north = QUALITY['bounds']
    v = (lat - south) / max(north - south, 1e-9)
    h = (lon - west) / max(east - west, 1e-9)
    ns = 'شمال' if v >= 0.66 else 'وسط' if v >= 0.33 else 'جنوب'
    ew = 'شرق' if h >= 0.66 else 'وسط' if h >= 0.33 else 'غرب'
    if ns == 'وسط' and ew == 'وسط':
        return 'وسط حائل'
    if ns == 'وسط':
        return f'{ew} حائل'
    if ew == 'وسط':
        return f'{ns} حائل'
    return f'{ns} {ew} حائل'


def describe_location(
    lat: float,
    lon: float,
    *,
    accuracy_m: float | None = None,
    place_hint: str | None = None,
) -> dict[str, Any]:
    """Build a precise location payload for status / map APIs.

    Prefer the client reverse-geocoded place_hint (real OSM name). Never invent
    quadrant labels like «شرق حائل» as the primary place name.
    """
    district, dist_m = nearest_hail_district(lat, lon)
    inside = in_hail_bounds(lat, lon)
    sector = sector_label_precise(lat, lon)
    hint = (place_hint or '').strip()
    if hint:
        place = hint
    elif district and dist_m is not None and dist_m <= 1200 and inside:
        place = district
    else:
        place = f'{round(lat, 5)}, {round(lon, 5)}'
    return {
        'lat': round(lat, 6),
        'lon': round(lon, 6),
        'accuracy_m': round(accuracy_m, 1) if accuracy_m is not None else None,
        'sector': sector,
        'place': place,
        'district': district if inside or (dist_m is not None and dist_m <= 12000) else None,
        'district_distance_m': round(dist_m, 1) if dist_m is not None else None,
        'in_hail': inside,
    }
