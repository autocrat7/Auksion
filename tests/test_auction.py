import pytest
from datetime import datetime, timedelta
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import CarAuctionItem, CarBid, CarComment, SupportTicket, User
from app.crud import hash_password

# Isolated test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_car_auction.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    # Create test admin
    admin = User(
        first_name="Valiyev",
        last_name="Jahongir (Admin)",
        phone="+998901234567",
        password_hash=hash_password("admin123"),
        is_admin=True,
        balance_usd=500000.0
    )
    db.add(admin)
    db.commit()
    db.close()
    yield
    Base.metadata.drop_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_health_check():
    """Verify DevOps healthcheck endpoint responds with healthy status."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"] == "connected"
    assert "Valiyev Jahongir" in data["authors"]
    assert "Xaitqulov Baxtiyor" in data["authors"]


def test_get_cars_list():
    """Test retrieving list of car auctions."""
    response = client.get("/api/items")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_car_auction_lot():
    """Test creating a new car auction item."""
    payload = {
        "title": "Chevrolet Cobalt 1.5 LTZ",
        "brand": "Chevrolet",
        "model_name": "Cobalt",
        "year": 2023,
        "mileage_km": 12000,
        "transmission": "Avtomat",
        "fuel_type": "Benzin",
        "city": "Toshkent",
        "starting_price_usd": 10500.0,
        "min_increment_usd": 100.0,
        "duration_minutes": 180,
        "created_by": "Valiyev Jahongir",
        "description": "Ideal holatda yangi Cobalt."
    }
    response = client.post("/api/items", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["current_price_usd"] == 10500.0
    assert data["status"] == "active"
    assert "id" in data


def test_place_valid_car_bid():
    """Test placing a valid bid on an active car lot."""
    car_res = client.post("/api/items", json={
        "title": "BYD Song Plus EV 2024",
        "brand": "BYD",
        "model_name": "Song Plus",
        "year": 2024,
        "mileage_km": 3000,
        "transmission": "Avtomat",
        "fuel_type": "Elektr",
        "city": "Toshkent",
        "starting_price_usd": 25000.0,
        "min_increment_usd": 200.0,
        "duration_minutes": 120
    })
    car_id = car_res.json()["id"]

    # Place bid: 25,000 + 200 = 25,200 min required
    bid_payload = {
        "bidder_name": "Xaitqulov Baxtiyor",
        "amount_usd": 25500.0
    }
    bid_res = client.post(f"/api/items/{car_id}/bid", json=bid_payload)
    assert bid_res.status_code == 200
    bid_data = bid_res.json()
    assert bid_data["bidder_name"] == "Xaitqulov Baxtiyor"
    assert bid_data["amount_usd"] == 25500.0

    # Verify car detail reflects new price and winner
    detail = client.get(f"/api/items/{car_id}").json()
    assert detail["current_price_usd"] == 25500.0
    assert detail["winner_name"] == "Xaitqulov Baxtiyor"


def test_reject_low_car_bid():
    """Test rejecting bid below current price + minimum step."""
    car_res = client.post("/api/items", json={
        "title": "Chevrolet Tracker Test",
        "brand": "Chevrolet",
        "model_name": "Tracker",
        "year": 2023,
        "starting_price_usd": 15000.0,
        "min_increment_usd": 200.0,
        "duration_minutes": 60
    })
    car_id = car_res.json()["id"]

    bid_res = client.post(f"/api/items/{car_id}/bid", json={
        "bidder_name": "Past Taklif",
        "amount_usd": 15100.0
    })
    assert bid_res.status_code == 400
    assert "kamida" in bid_res.json()["detail"].lower()


def test_add_car_comment():
    """Test posting a question/comment on a car lot."""
    car_res = client.post("/api/items", json={
        "title": "Kia K5 GT Test",
        "brand": "Kia",
        "model_name": "K5",
        "year": 2023,
        "starting_price_usd": 28000.0,
        "duration_minutes": 60
    })
    car_id = car_res.json()["id"]

    comment_res = client.post(f"/api/items/{car_id}/comment", json={
        "author_name": "Azizbek Q.",
        "text": "Kraskasi toza, petnosi yo'qmi?"
    })
    assert comment_res.status_code == 200
    c_data = comment_res.json()
    assert c_data["author_name"] == "Azizbek Q."
    assert "petnosi" in c_data["text"]

    detail = client.get(f"/api/items/{car_id}").json()
    assert len(detail["comments"]) >= 1


def test_submit_support_ticket():
    """Test user submitting a support inquiry."""
    ticket_payload = {
        "user_name": "Valiyev Jahongir",
        "phone": "+998 90 123-45-67",
        "subject": "Auksionda ishtirok etish bo'yicha",
        "message": "Avtomobil yutib olinganda lizing imkoniyati bormi?"
    }
    res = client.post("/api/support", json=ticket_payload)
    assert res.status_code == 201
    data = res.json()
    assert data["user_name"] == ticket_payload["user_name"]
    assert data["status"] == "open"


def test_stats_endpoint():
    """Test dashboard stats endpoint."""
    res = client.get("/api/stats")
    assert res.status_code == 200
    data = res.json()
    assert "total_cars" in data
    assert "active_auctions" in data
    assert "total_bids" in data
    assert "total_comments" in data


# ===================== USER AUTH & ADMIN TESTS =====================

def test_user_registration_and_login():
    """Test registering a new buyer and logging in."""
    reg_payload = {
        "first_name": "Sardor",
        "last_name": "Mirzayev",
        "phone": "+998935554433",
        "password": "secretpassword"
    }
    reg_res = client.post("/api/auth/register", json=reg_payload)
    assert reg_res.status_code == 201
    reg_data = reg_res.json()
    assert "token" in reg_data
    assert reg_data["user"]["first_name"] == "Sardor"

    # Login
    login_res = client.post("/api/auth/login", json={
        "phone": "+998935554433",
        "password": "secretpassword"
    })
    assert login_res.status_code == 200
    login_data = login_res.json()
    token = login_data["token"]

    # Check /me
    me_res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me_res.status_code == 200
    assert me_res.json()["phone"] == "+998935554433"


def test_admin_flow():
    """Test admin login, overview, car edit, and delete."""
    # 1. Admin Login
    admin_login = client.post("/api/auth/login", json={
        "phone": "admin",
        "password": "admin123"
    })
    assert admin_login.status_code == 200
    admin_token = admin_login.json()["token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}

    # 2. Overview
    overview_res = client.get("/api/admin/overview", headers=admin_headers)
    assert overview_res.status_code == 200
    overview = overview_res.json()
    assert "stats" in overview
    assert "recent_bids" in overview

    # 3. Create a lot and update it
    car_res = client.post("/api/items", json={
        "title": "Admin Test Car",
        "brand": "Toyota",
        "model_name": "Camry",
        "year": 2022,
        "starting_price_usd": 20000.0,
        "duration_minutes": 100
    })
    car_id = car_res.json()["id"]

    # Admin updates car status
    update_res = client.put(f"/api/admin/items/{car_id}", json={
        "current_price_usd": 22000.0,
        "status": "completed"
    }, headers=admin_headers)
    assert update_res.status_code == 200
    assert update_res.json()["status"] == "completed"

    # Admin deletes car
    del_res = client.delete(f"/api/admin/items/{car_id}", headers=admin_headers)
    assert del_res.status_code == 200

    # Verify car is gone
    get_res = client.get(f"/api/items/{car_id}")
    assert get_res.status_code == 404
