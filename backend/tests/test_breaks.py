from fastapi.testclient import TestClient

from sdc.domain.models import BreakType


def test_lists_sample_breaks_covering_all_six_types(client: TestClient) -> None:
    response = client.get("/api/breaks")

    assert response.status_code == 200
    types = {b["break_type"] for b in response.json()}
    assert types == {t.value for t in BreakType}


def test_filters_by_break_type(client: TestClient) -> None:
    response = client.get("/api/breaks", params={"break_type": "ssi_mismatch"})

    assert response.status_code == 200
    body = response.json()
    assert body
    assert all(b["break_type"] == "ssi_mismatch" for b in body)


def test_rejects_unknown_break_type(client: TestClient) -> None:
    assert client.get("/api/breaks", params={"break_type": "nope"}).status_code == 422


def test_get_missing_break_returns_404(client: TestClient) -> None:
    assert client.get("/api/breaks/BRK-9999").status_code == 404
