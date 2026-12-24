from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok_and_request_id():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert body["data"]["status"] == "ok"
    assert response.headers["X-Request-ID"].startswith("req_")


def test_market_overview_has_three_markets_and_mock_warning():
    response = client.get("/api/v1/market/overview")
    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert len(body["data"]["markets"]) == 3
    assert len(body["data"]["sample_stocks"]) == 9
    assert "MOCK_DATA" in body["warnings"]


def test_stock_detail_returns_quote_and_empty_sections():
    response = client.get("/api/v1/stocks/CN:600519")
    assert response.status_code == 200
    body = response.json()
    assert body["data"]["stock"]["name"] == "贵州茅台"
    assert body["data"]["quote"]["source"] == "mock"
    assert body["data"]["financials"] == []


def test_unknown_stock_returns_structured_404():
    response = client.get("/api/v1/stocks/CN:000000")
    assert response.status_code == 404
    body = response.json()
    assert body["ok"] is False
    assert body["error"]["code"] == "STOCK_NOT_FOUND"


def test_securities_search_filters_sample_stocks():
    response = client.get("/api/v1/securities", params={"q": "腾讯"})
    assert response.status_code == 200
    body = response.json()
    assert len(body["data"]["items"]) == 1
    assert body["data"]["items"][0]["security_id"] == "HK:00700"
