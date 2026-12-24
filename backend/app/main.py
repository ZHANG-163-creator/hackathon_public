import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from . import config
from .schemas import (
    DependencyStatus,
    Envelope,
    ErrorEnvelope,
    HealthData,
    OverviewData,
    Quote,
    SecurityListData,
    StockDetailData,
    StockInfo,
    VersionData,
)

DATA_PATH = Path(__file__).parent / "data" / "mock_overview.json"
MOCK_OVERVIEW = json.loads(DATA_PATH.read_text(encoding="utf-8"))
STOCK_BY_ID = {
    item["security_id"]: item for item in MOCK_OVERVIEW["sample_stocks"]
}

app = FastAPI(
    title="三市罗盘 API",
    version=config.APP_VERSION,
    description=(
        "AI 投资助手「三市罗盘」后端。当前为第一周 Mock 骨架，"
        "所有行情均为模拟数据，仅用于开发联调，不构成投资建议。"
    ),
)


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request.state.request_id = (
        request.headers.get("X-Request-ID") or f"req_{uuid.uuid4().hex[:12]}"
    )
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.request_id
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Request-ID"],
)


def utc_now() -> str:
    return (
        datetime.now(timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )


def envelope(
    request: Request,
    data,
    *,
    source: str = "mock",
    warnings: list[str] | None = None,
    as_of: str | None = None,
) -> dict:
    return {
        "ok": True,
        "request_id": getattr(request.state, "request_id", "req_unknown"),
        "as_of": as_of or utc_now(),
        "source": source,
        "data": data,
        "warnings": warnings or [],
    }


@app.get("/")
def root():
    return {"name": "三市罗盘 API", "docs": "/docs", "health": "/api/v1/health"}


@app.get("/api/v1/health", response_model=Envelope[HealthData], tags=["system"])
def health(request: Request):
    data = HealthData(
        status="ok",
        service="sanshi-luopan-backend",
        version=config.APP_VERSION,
        dependencies=[
            DependencyStatus(name="database", status="not_configured"),
            DependencyStatus(name="data_source", status=config.DATA_MODE),
        ],
        time=utc_now(),
    )
    return envelope(request, data=data, source="system")


@app.get("/api/v1/version", response_model=Envelope[VersionData], tags=["system"])
def version(request: Request):
    data = VersionData(
        app_version=config.APP_VERSION,
        contract_version=config.CONTRACT_VERSION,
        git_sha=config.GIT_SHA,
        snapshot_id=config.SNAPSHOT_ID,
        model_version=config.MODEL_VERSION,
    )
    return envelope(request, data=data, source="system")


@app.get(
    "/api/v1/market/overview",
    response_model=Envelope[OverviewData],
    tags=["market"],
)
def market_overview(request: Request):
    data = OverviewData(**MOCK_OVERVIEW)
    return envelope(request, data=data, source="mock", warnings=["MOCK_DATA"])


@app.get(
    "/api/v1/securities",
    response_model=Envelope[SecurityListData],
    tags=["stocks"],
)
def securities(request: Request, q: str = ""):
    query = q.strip().lower()
    items = [
        StockInfo(**item)
        for item in MOCK_OVERVIEW["sample_stocks"]
        if not query
        or query in item["name"].lower()
        or query in item["ticker"].lower()
        or query in item["security_id"].lower()
    ]
    data = SecurityListData(query=q, items=items)
    return envelope(request, data=data, source="mock", warnings=["MOCK_DATA"])


@app.get(
    "/api/v1/stocks/{security_id}",
    response_model=Envelope[StockDetailData],
    responses={404: {"model": ErrorEnvelope}},
    tags=["stocks"],
)
def stock_detail(security_id: str, request: Request):
    raw = STOCK_BY_ID.get(security_id)
    if raw is None:
        return JSONResponse(
            status_code=404,
            content={
                "ok": False,
                "request_id": getattr(request.state, "request_id", "req_unknown"),
                "error": {
                    "code": "STOCK_NOT_FOUND",
                    "message": f"未找到样本股：{security_id}",
                    "retryable": False,
                },
            },
        )

    stock = StockInfo(**raw)
    data = StockDetailData(
        stock=stock,
        quote=Quote(
            price=stock.price,
            change_pct=stock.change_pct,
            as_of=utc_now(),
            source="mock",
        ),
    )
    return envelope(request, data=data, source="mock", warnings=["MOCK_DATA"])
