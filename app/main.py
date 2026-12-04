from pathlib import Path
from datetime import datetime
from contextlib import asynccontextmanager
from typing import Optional, List
from fastapi import FastAPI, Depends, HTTPException, Request, Header, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.config import settings
from app.database import engine, Base, get_db, SessionLocal
from app import crud, models, schemas

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create tables and seed initial database
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        crud.seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="AvtoZor Auksion - Avtomobil Savdosi",
    version=settings.APP_VERSION,
    description="DevOps Basics fani uchun maxsus Avtomobil Auksioni Platformasi. Mualliflar: Valiyev Jahongir, Xaitqulov Baxtiyor",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


# ===================== AUTH DEPENDENCIES =====================

def get_current_user_optional(
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db)
) -> Optional[models.User]:
    """Extract user from Bearer token if provided."""
    if not authorization:
        return None
    token = authorization.replace("Bearer ", "").strip()
    payload = crud.verify_access_token(token)
    if not payload:
        return None
    return crud.get_user_by_id(db, payload.get("uid"))


def get_current_user_required(
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db)
) -> models.User:
    """Require valid user authentication."""
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tizimga kirish talab qilinadi. Iltimos, hisobingizga kiring yoki ro'yxatdan o'ting."
        )
    token = authorization.replace("Bearer ", "").strip()
    payload = crud.verify_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Kirish sessiyasi eskirgan yoki yaroqsiz. Qaytadan kiring."
        )
    user = crud.get_user_by_id(db, payload.get("uid"))
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Foydalanuvchi topilmadi.")
    return user


def get_admin_user_required(
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db)
) -> models.User:
    """Require Admin privileges."""
    user = get_current_user_required(authorization, db)
    if not user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin huquqlari talab qilinadi! Faqat administratorlar uchun ruxsat berilgan."
        )
    return user


# ===================== WEB UI ROUTES =====================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request, db: Session = Depends(get_db)):
    """Render main Abozor-style Car Auction platform."""
    cars = crud.get_cars(db)
    stats = crud.get_stats(db)
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "cars": cars,
            "stats": stats,
            "authors": settings.AUTHORS,
            "course": settings.COURSE,
            "version": settings.APP_VERSION,
            "app_name": "AvtoZor Auksion"
        }
    )


@app.get("/admin", response_class=HTMLResponse)
async def admin_page(request: Request):
    """Render Admin Control Dashboard."""
    return templates.TemplateResponse(
        request=request,
        name="admin.html",
        context={
            "authors": settings.AUTHORS,
            "course": settings.COURSE,
            "version": settings.APP_VERSION,
            "app_name": "AvtoZor Auksion | Boshqaruv Paneli"
        }
    )


# ===================== AUTH REST API =====================

@app.post("/api/auth/register", response_model=schemas.AuthTokenResponse, status_code=status.HTTP_201_CREATED, tags=["Authentication"])
def register_user(user_in: schemas.UserRegister, db: Session = Depends(get_db)):
    """Register a new user with first_name, last_name, phone and password."""
    user, error = crud.register_user(db, user_in)
    if error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    token = crud.create_access_token(user)
    return {"token": token, "user": user}


@app.post("/api/auth/login", response_model=schemas.AuthTokenResponse, tags=["Authentication"])
def login_user(login_in: schemas.UserLogin, db: Session = Depends(get_db)):
    """Login with phone number (or 'admin') and password."""
    user = crud.authenticate_user(db, login_in.phone, login_in.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Telefon raqami yoki parol noto'g'ri kiritildi!"
        )
    token = crud.create_access_token(user)
    return {"token": token, "user": user}


@app.get("/api/auth/me", response_model=schemas.UserResponse, tags=["Authentication"])
def get_me(user: models.User = Depends(get_current_user_required)):
    """Fetch currently authenticated user profile."""
    return user


# ===================== PUBLIC CAR AUCTION API =====================

@app.get("/api/items", response_model=List[schemas.CarResponse], tags=["Car Auction"])
def list_cars(
    brand: Optional[str] = "all",
    fuel_type: Optional[str] = "all",
    transmission: Optional[str] = "all",
    status: Optional[str] = "all",
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Retrieve filtered car lots."""
    return crud.get_cars(
        db,
        brand=brand,
        fuel_type=fuel_type,
        transmission=transmission,
        status=status,
        search=search
    )


@app.get("/api/items/{car_id}", response_model=schemas.CarDetailResponse, tags=["Car Auction"])
def get_car_detail(car_id: int, db: Session = Depends(get_db)):
    """Fetch details of a single car with bid history and user comments."""
    car = crud.get_car(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Avtomobil topilmadi")
    return car


@app.post("/api/items", response_model=schemas.CarResponse, status_code=status.HTTP_201_CREATED, tags=["Car Auction"])
def create_car_lot(car_in: schemas.CarCreate, db: Session = Depends(get_db)):
    """Add a new car lot to auction."""
    return crud.create_car(db, car_in)


@app.post("/api/items/{car_id}/bid", response_model=schemas.BidResponse, tags=["Bidding"])
def place_bid(
    car_id: int,
    bid_in: schemas.BidCreate,
    current_user: Optional[models.User] = Depends(get_current_user_optional),
    db: Session = Depends(get_db)
):
    """Place a bid on a car lot. If user is logged in, automatically binds their identity."""
    user_id = current_user.id if current_user else bid_in.user_id
    if current_user and not bid_in.bidder_name:
        bid_in.bidder_name = f"{current_user.first_name} {current_user.last_name}"

    bid, error = crud.place_car_bid(db, car_id, bid_in, user_id=user_id)
    if error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return bid


@app.post("/api/items/{car_id}/comment", response_model=schemas.CommentResponse, tags=["Comments / Discussion"])
def add_car_comment(
    car_id: int,
    comment_in: schemas.CommentCreate,
    current_user: Optional[models.User] = Depends(get_current_user_optional),
    db: Session = Depends(get_db)
):
    """Post an inquiry or comment on a car lot."""
    user_id = current_user.id if current_user else comment_in.user_id
    if current_user and not comment_in.author_name:
        comment_in.author_name = f"{current_user.first_name} {current_user.last_name}"

    comment, error = crud.add_comment(db, car_id, comment_in, user_id=user_id)
    if error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return comment


@app.post("/api/support", response_model=schemas.SupportResponse, status_code=status.HTTP_201_CREATED, tags=["Support"])
def submit_support(ticket_in: schemas.SupportCreate, db: Session = Depends(get_db)):
    """Submit a customer support request / inquiry."""
    return crud.create_support_ticket(db, ticket_in)


@app.get("/api/stats", response_model=schemas.StatsResponse, tags=["Analytics"])
def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get overall platform metrics."""
    return crud.get_stats(db)


# ===================== ADMIN REST API =====================

@app.get("/api/admin/overview", response_model=schemas.AdminOverviewResponse, tags=["Admin"])
def get_admin_overview(
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """Get aggregated metrics and recent items for Admin dashboard."""
    stats = crud.get_stats(db)
    recent_bids = crud.get_all_bids(db, limit=20)
    recent_users = crud.get_all_users(db)[:20]
    tickets = crud.get_support_tickets(db)[:20]
    return {
        "stats": stats,
        "recent_bids": recent_bids,
        "recent_users": recent_users,
        "support_tickets": tickets
    }


@app.get("/api/admin/users", response_model=List[schemas.UserResponse], tags=["Admin"])
def list_admin_users(
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """List all registered platform users."""
    return crud.get_all_users(db)


@app.get("/api/admin/bids", response_model=List[schemas.BidResponse], tags=["Admin"])
def list_admin_bids(
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """List all bids across all cars."""
    return crud.get_all_bids(db, limit=100)


@app.get("/api/admin/comments", response_model=List[schemas.CommentResponse], tags=["Admin"])
def list_admin_comments(
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """List all comments for moderation."""
    return crud.get_all_comments(db, limit=100)


@app.delete("/api/admin/comments/{comment_id}", tags=["Admin"])
def delete_admin_comment(
    comment_id: int,
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """Delete a user comment (moderation)."""
    success = crud.delete_comment(db, comment_id)
    if not success:
        raise HTTPException(status_code=404, detail="Izoh topilmadi.")
    return {"message": "Izoh muvaffaqiyatli o'chirildi."}


@app.put("/api/admin/items/{car_id}", response_model=schemas.CarResponse, tags=["Admin"])
def update_admin_car(
    car_id: int,
    car_update: schemas.CarUpdate,
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """Update car status, starting/current price, or details."""
    car = crud.update_car(db, car_id, car_update)
    if not car:
        raise HTTPException(status_code=404, detail="Avtomobil topilmadi.")
    return car


@app.delete("/api/admin/items/{car_id}", tags=["Admin"])
def delete_admin_car(
    car_id: int,
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """Delete a car lot from auction."""
    success = crud.delete_car(db, car_id)
    if not success:
        raise HTTPException(status_code=404, detail="Avtomobil topilmadi.")
    return {"message": "Avtomobil muvaffaqiyatli o'chirildi."}


@app.get("/api/admin/support", response_model=List[schemas.SupportResponse], tags=["Admin"])
def list_admin_support(
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """List support tickets."""
    return crud.get_support_tickets(db)


@app.put("/api/admin/support/{ticket_id}", response_model=schemas.SupportResponse, tags=["Admin"])
def update_admin_support_status(
    ticket_id: int,
    update_in: schemas.SupportUpdate,
    admin: models.User = Depends(get_admin_user_required),
    db: Session = Depends(get_db)
):
    """Update support ticket status (open, in_progress, resolved)."""
    ticket = crud.update_support_status(db, ticket_id, update_in.status)
    if not ticket:
        raise HTTPException(status_code=404, detail="Murojaat topilmadi.")
    return ticket


# ===================== DEVOPS HEALTH MONITORING =====================

@app.get("/api/health", response_model=schemas.HealthResponse, tags=["DevOps Health"])
@app.get("/health", tags=["DevOps Health"])
def health_check(db: Session = Depends(get_db)):
    """DevOps liveness / readiness probe."""
    db_status = "connected"
    try:
        db.execute(text("SELECT 1"))
    except Exception as e:
        db_status = f"unhealthy: {str(e)}"
        return JSONResponse(
            status_code=503,
            content={
                "status": "degraded",
                "database": db_status,
                "timestamp": datetime.utcnow().isoformat()
            }
        )

    return {
        "status": "healthy",
        "database": db_status,
        "timestamp": datetime.utcnow().isoformat(),
        "app_name": "AvtoZor Auksion",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "authors": settings.AUTHORS,
        "course": settings.COURSE
    }
