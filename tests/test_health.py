from fastapi.testclient import TestClient

from app.main import create_app

client = TestClient(create_app())


def test_health_returns_ok() -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "sentinelmind"}


def test_lovable_preview_origin_is_allowed() -> None:
    response = client.get(
        "/api/health",
        headers={"Origin": "https://preview-abc.lovable.app"},
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "https://preview-abc.lovable.app"


def test_unknown_origin_is_not_reflected() -> None:
    response = client.get(
        "/api/health",
        headers={"Origin": "https://evil.example"},
    )

    assert response.status_code == 200
    assert "access-control-allow-origin" not in response.headers


def test_unknown_route_returns_json_error() -> None:
    response = client.get("/api/missing")

    assert response.status_code == 404
    assert "detail" in response.json()
