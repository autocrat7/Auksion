from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


# ===================== USER & AUTH =====================

class UserRegister(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=100, description="Ism")
    last_name: str = Field(..., min_length=2, max_length=100, description="Familiya")
    phone: str = Field(..., min_length=7, max_length=50, description="Telefon raqami (masalan: +998901234567)")
    password: str = Field(..., min_length=4, max_length=100, description="Parol")


class UserLogin(BaseModel):
    phone: str = Field(..., min_length=3, max_length=50, description="Telefon raqami yoki login")
    password: str = Field(..., min_length=3, max_length=100, description="Parol")


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    phone: str
    is_admin: bool
    balance_usd: float
    created_at: datetime


class AuthTokenResponse(BaseModel):
    token: str
    user: UserResponse


# ===================== BIDS =====================

class BidCreate(BaseModel):
    bidder_name: str = Field(..., min_length=2, max_length=100, description="Ism yoki ishtirokchi nomi")
    amount_usd: float = Field(..., gt=0, description="Taklif qilingan summa (USD)")
    user_id: Optional[int] = None


class BidResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_id: int
    user_id: Optional[int] = None
    bidder_name: str
    amount_usd: float
    created_at: datetime


# ===================== COMMENTS =====================

class CommentCreate(BaseModel):
    author_name: str = Field(..., min_length=2, max_length=100, description="Muallif ismi")
    text: str = Field(..., min_length=3, max_length=1000, description="Izoh yoki savol matni")
    user_id: Optional[int] = None


class CommentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_id: int
    user_id: Optional[int] = None
    author_name: str
    text: str
    created_at: datetime


# ===================== CAR AUCTION ITEMS =====================

class CarCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=200, description="Avtomobil nomi")
    brand: str = Field(..., min_length=2, max_length=100, description="Markasi (Chevrolet, BYD, Toyota...)")
    model_name: str = Field(..., min_length=1, max_length=100, description="Modeli (Cobalt, Tracker...)")
    year: int = Field(..., ge=1990, le=2026, description="Ishlab chiqarilgan yili")
    mileage_km: int = Field(default=0, ge=0, description="Yurgan masofasi (km)")
    transmission: str = Field(default="Avtomat", description="Uzatma qutisi")
    fuel_type: str = Field(default="Benzin", description="Yoqilg'i turi")
    city: str = Field(default="Toshkent", description="Shahar / Viloyat")
    starting_price_usd: float = Field(..., gt=0, description="Boshlang'ich narx (USD)")
    min_increment_usd: Optional[float] = Field(100.0, gt=0, description="Minimal oshirish qadami (USD)")
    image_url: Optional[str] = Field(None, description="Avtomobil rasmi URL manzili")
    badge: Optional[str] = Field("PRO", description="Belgisi (PRO, PLUS, TOP)")
    created_by: Optional[str] = Field("Avtosalon", description="Sotuvchi")
    duration_minutes: int = Field(default=120, gt=0, description="Auksion davomiyligi (daqiqalarda)")
    description: Optional[str] = Field(None, description="Qo'shimcha ma'lumotlar")


class CarUpdate(BaseModel):
    title: Optional[str] = None
    starting_price_usd: Optional[float] = None
    current_price_usd: Optional[float] = None
    status: Optional[str] = None
    badge: Optional[str] = None
    image_url: Optional[str] = None
    description: Optional[str] = None


class CarResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    brand: str
    model_name: str
    year: int
    mileage_km: int
    transmission: str
    fuel_type: str
    city: str
    starting_price_usd: float
    current_price_usd: float
    min_increment_usd: float
    image_url: Optional[str]
    badge: str
    status: str
    winner_name: Optional[str]
    created_by: str
    end_time: datetime
    created_at: datetime
    description: Optional[str]
    bids_count: int = 0
    comments_count: int = 0


class CarDetailResponse(CarResponse):
    bids: List[BidResponse] = []
    comments: List[CommentResponse] = []


# ===================== SUPPORT TICKET =====================

class SupportCreate(BaseModel):
    user_name: str = Field(..., min_length=2, max_length=100, description="Ismingiz")
    phone: str = Field(..., min_length=7, max_length=50, description="Telefon raqamingiz")
    subject: Optional[str] = Field("Auksion bo'yicha murojaat", description="Mavzu")
    message: str = Field(..., min_length=5, max_length=2000, description="Xabar matni")


class SupportUpdate(BaseModel):
    status: str = Field(..., description="Yangi holat: open, in_progress, resolved")


class SupportResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_name: str
    phone: str
    subject: str
    message: str
    status: str
    created_at: datetime


# ===================== HEALTH & STATS =====================

class HealthResponse(BaseModel):
    status: str
    database: str
    timestamp: str
    app_name: str
    version: str
    environment: str
    authors: List[str]
    course: str


class StatsResponse(BaseModel):
    total_cars: int
    active_auctions: int
    completed_auctions: int
    total_bids: int
    total_users: int = 0
    total_volume_usd: float
    total_comments: int


class AdminOverviewResponse(BaseModel):
    stats: StatsResponse
    recent_bids: List[BidResponse]
    recent_users: List[UserResponse]
    support_tickets: List[SupportResponse]
