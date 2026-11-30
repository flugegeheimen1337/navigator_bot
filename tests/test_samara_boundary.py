import json
from pathlib import Path

from shapely.geometry import Point, shape

BOUNDARY = Path(__file__).resolve().parents[1] / "data" / "samara-city.geojson"


def load_geometry():
    payload = json.loads(BOUNDARY.read_text(encoding="utf-8"))
    feature = payload["features"][0]
    return feature, shape(feature["geometry"])


def test_boundary_is_samara_city_district():
    feature, geometry = load_geometry()
    properties = feature["properties"]

    assert properties["osm_type"] == "relation"
    assert properties["osm_id"] == 287507
    assert "Самара" in properties["display_name"]
    assert geometry.is_valid
    assert geometry.geom_type == "Polygon"


def test_known_points():
    _, geometry = load_geometry()
    inside = {
        "lenin_square": (53.1959, 50.1002),
        "railway_station": (53.1860, 50.1210),
        "upravlenchesky": (53.3480, 50.2430),
    }
    outside = {
        "tolyatti": (53.5078, 49.4200),
        "novokuybyshevsk": (53.0950, 49.9470),
        "moscow": (55.7558, 37.6173),
    }

    for name, (latitude, longitude) in inside.items():
        assert geometry.covers(Point(longitude, latitude)), name
    for name, (latitude, longitude) in outside.items():
        assert not geometry.covers(Point(longitude, latitude)), name
