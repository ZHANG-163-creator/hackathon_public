from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class Envelope(BaseModel, Generic[T]):
    ok: bool = True
    request_id: str
    as_of: str
    source: str
    data: T
    warnings: list[str] = Field(default_factory=list)


class ErrorInfo(BaseModel):
    code: str
    message: str
    retryable: bool = False


class ErrorEnvelope(BaseModel):
    ok: bool = False
    request_id: str
    error: ErrorInfo


class DependencyStatus(BaseModel):
    name: str
    status: str


class HealthData(BaseModel):
    status: str
    service: str
    version: str
    dependencies: list[DependencyStatus]
    time: str


class VersionData(BaseModel):
    app_version: str
    contract_version: str
    git_sha: str
    snapshot_id: str
    model_version: str


class IndexInfo(BaseModel):
    security_id: str
    name: str
    value: float
    change_pct: float
    currency: str
    as_of: str


class MarketInfo(BaseModel):
    market: str
    name: str
    index: IndexInfo


class StockInfo(BaseModel):
    security_id: str
    ticker: str
    name: str
    market: str
    currency: str
    price: float
    change_pct: float


class OverviewData(BaseModel):
    markets: list[MarketInfo]
    sample_stocks: list[StockInfo]
    disclaimer: str


class Quote(BaseModel):
    price: float
    change_pct: float
    as_of: str
    source: str


class StockDetailData(BaseModel):
    stock: StockInfo
    quote: Quote
    financials: list[dict[str, Any]] = Field(default_factory=list)
    news: list[dict[str, Any]] = Field(default_factory=list)
    holders: list[dict[str, Any]] = Field(default_factory=list)


class SecurityListData(BaseModel):
    query: str
    items: list[StockInfo]
