from geopy.distance import geodesic


def distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return geodesic distance between two points in kilometers."""

    return float(geodesic((lat1, lon1), (lat2, lon2)).km)

