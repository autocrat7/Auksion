import hmac
import hashlib
import base64
import json
import time
import secrets
from datetime import datetime, timedelta
from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func, or_

from app.models import CarAuctionItem, CarBid, CarComment, SupportTicket, User
from app.schemas import (
    CarCreate, CarUpdate, BidCreate, CommentCreate, 
    SupportCreate, UserRegister
)
from app.seed_cars import get_cars_dataset

AUTH_SECRET_KEY = "devops-auction-secret-key-jahongir-baxtiyor-2026"


# ===================== PASSWORD HASHING & TOKENS =====================

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode('utf-8')).hexdigest()
    return f"{salt}${hashed}"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    if not hashed_password or "$" not in hashed_password:
        return False
    try:
        salt, hashed = hashed_password.split("$", 1)
        test_hash = hashlib.sha256((salt + plain_password).encode('utf-8')).hexdigest()
        return hmac.compare_digest(test_hash, hashed)
    except Exception:
        return False


def create_access_token(user: User) -> str:
    payload = {
        "uid": user.id,
        "phone": user.phone,
        "name": f"{user.first_name} {user.last_name}",
        "is_admin": user.is_admin,
        "ts": int(time.time())
    }
    raw = json.dumps(payload)
    b64 = base64.urlsafe_b64encode(raw.encode('utf-8')).decode('utf-8')
    sig = hmac.new(AUTH_SECRET_KEY.encode('utf-8'), b64.encode('utf-8'), hashlib.sha256).hexdigest()
    return f"{b64}.{sig}"


def verify_access_token(token: str) -> Optional[dict]:
    if not token or "." not in token:
        return None
    try:
        b64, sig = token.split(".", 1)
        expected_sig = hmac.new(AUTH_SECRET_KEY.encode('utf-8'), b64.encode('utf-8'), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, expected_sig):
            return None
        raw = base64.urlsafe_b64decode(b64.encode('utf-8')).decode('utf-8')
        return json.loads(raw)
    except Exception:
        return None


# ===================== USER MANAGEMENT =====================

def get_user_by_phone(db: Session, phone: str) -> Optional[User]:
    clean_phone = phone.strip().replace(" ", "").replace("-", "")
    return db.query(User).filter(
        or_(User.phone == phone.strip(), User.phone == clean_phone)
    ).first()


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def register_user(db: Session, user_in: UserRegister) -> Tuple[Optional[User], Optional[str]]:
    existing = get_user_by_phone(db, user_in.phone)
    if existing:
        return None, "Ushbu telefon raqami allaqachon ro'yxatdan o'tgan!"

    pw_hash = hash_password(user_in.password)
    user = User(
        first_name=user_in.first_name.strip(),
        last_name=user_in.last_name.strip(),
        phone=user_in.phone.strip(),
        password_hash=pw_hash,
        is_admin=False,
        balance_usd=50000.0,
        created_at=datetime.utcnow()
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user, None


def authenticate_user(db: Session, phone_or_login: str, password: str) -> Optional[User]:
    # Allow 'admin' username shortcut or phone
    clean_val = phone_or_login.strip()
    if clean_val.lower() == "admin":
        user = db.query(User).filter(User.is_admin == True).first()
    else:
        user = get_user_by_phone(db, clean_val)

    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def get_all_users(db: Session) -> List[User]:
    return db.query(User).order_by(User.created_at.desc()).all()


# ===================== CAR AUCTION LOGIC =====================

def close_expired_cars(db: Session) -> int:
    """Checks and closes car auctions whose end_time has passed."""
    now = datetime.utcnow()
    expired = db.query(CarAuctionItem).filter(
        CarAuctionItem.status == "active",
        CarAuctionItem.end_time <= now
    ).all()

    closed_count = 0
    for item in expired:
        item.status = "completed"
        highest_bid = db.query(CarBid).filter(CarBid.item_id == item.id).order_by(CarBid.amount_usd.desc()).first()
        if highest_bid:
            item.winner_name = highest_bid.bidder_name
            item.current_price_usd = highest_bid.amount_usd
        closed_count += 1

    if closed_count > 0:
        db.commit()
    return closed_count


def get_cars(
    db: Session,
    brand: Optional[str] = None,
    fuel_type: Optional[str] = None,
    transmission: Optional[str] = None,
    status: Optional[str] = None,
    search: Optional[str] = None
) -> List[CarAuctionItem]:
    """Retrieve filtered car lots."""
    close_expired_cars(db)
    query = db.query(CarAuctionItem)

    if brand and brand != "all":
        query = query.filter(CarAuctionItem.brand == brand)
    if fuel_type and fuel_type != "all":
        query = query.filter(CarAuctionItem.fuel_type == fuel_type)
    if transmission and transmission != "all":
        query = query.filter(CarAuctionItem.transmission == transmission)
    if status and status != "all":
        query = query.filter(CarAuctionItem.status == status)
    if search and search.strip():
        term = f"%{search.strip().lower()}%"
        query = query.filter(
            or_(
                func.lower(CarAuctionItem.title).like(term),
                func.lower(CarAuctionItem.brand).like(term),
                func.lower(CarAuctionItem.model_name).like(term),
                func.lower(CarAuctionItem.city).like(term),
                func.lower(CarAuctionItem.description).like(term)
            )
        )

    items = query.order_by(CarAuctionItem.created_at.desc()).all()
    for item in items:
        item.bids_count = len(item.bids)
        item.comments_count = len(item.comments)
    return items


def get_car(db: Session, car_id: int) -> Optional[CarAuctionItem]:
    """Retrieve single car auction details with bids & comments."""
    close_expired_cars(db)
    item = db.query(CarAuctionItem).filter(CarAuctionItem.id == car_id).first()
    if item:
        item.bids_count = len(item.bids)
        item.comments_count = len(item.comments)
    return item


def create_car(db: Session, car_in: CarCreate) -> CarAuctionItem:
    """Create a new car lot."""
    now = datetime.utcnow()
    end_time = now + timedelta(minutes=car_in.duration_minutes)

    item = CarAuctionItem(
        title=car_in.title,
        brand=car_in.brand,
        model_name=car_in.model_name,
        year=car_in.year,
        mileage_km=car_in.mileage_km,
        transmission=car_in.transmission,
        fuel_type=car_in.fuel_type,
        city=car_in.city,
        starting_price_usd=car_in.starting_price_usd,
        current_price_usd=car_in.starting_price_usd,
        min_increment_usd=car_in.min_increment_usd or 100.0,
        image_url=car_in.image_url or "/static/images/cars/cobalt.jpg",
        badge=car_in.badge or "PRO",
        status="active",
        created_by=car_in.created_by or "Avtosalon",
        end_time=end_time,
        created_at=now,
        description=car_in.description
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    item.bids_count = 0
    item.comments_count = 0
    return item


def update_car(db: Session, car_id: int, car_update: CarUpdate) -> Optional[CarAuctionItem]:
    """Update car details or status."""
    item = db.query(CarAuctionItem).filter(CarAuctionItem.id == car_id).first()
    if not item:
        return None

    if car_update.title is not None:
        item.title = car_update.title
    if car_update.starting_price_usd is not None:
        item.starting_price_usd = car_update.starting_price_usd
    if car_update.current_price_usd is not None:
        item.current_price_usd = car_update.current_price_usd
    if car_update.status is not None:
        item.status = car_update.status
    if car_update.badge is not None:
        item.badge = car_update.badge
    if car_update.image_url is not None:
        item.image_url = car_update.image_url
    if car_update.description is not None:
        item.description = car_update.description

    db.commit()
    db.refresh(item)
    item.bids_count = len(item.bids)
    item.comments_count = len(item.comments)
    return item


def delete_car(db: Session, car_id: int) -> bool:
    """Delete a car lot."""
    item = db.query(CarAuctionItem).filter(CarAuctionItem.id == car_id).first()
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True


# ===================== BIDDING & COMMENTS =====================

def place_car_bid(db: Session, car_id: int, bid_in: BidCreate, user_id: Optional[int] = None) -> Tuple[Optional[CarBid], Optional[str]]:
    """Place a bid on a car auction item."""
    close_expired_cars(db)
    item = db.query(CarAuctionItem).filter(CarAuctionItem.id == car_id).first()
    if not item:
        return None, "Avtomobil topilmadi."

    if item.status != "active":
        return None, "Ushbu avtomobil bo'yicha auksion yakunlangan."

    if datetime.utcnow() >= item.end_time:
        item.status = "completed"
        db.commit()
        return None, "Auksion vaqti tugagan!"

    min_required = item.current_price_usd + item.min_increment_usd
    if bid_in.amount_usd < min_required:
        return None, f"Taklif kamida ${min_required:,.0f} bo'lishi shart (amaldagi narx + minimal qadam: ${item.min_increment_usd:,.0f})."

    new_bid = CarBid(
        item_id=item.id,
        user_id=user_id or bid_in.user_id,
        bidder_name=bid_in.bidder_name.strip(),
        amount_usd=bid_in.amount_usd,
        created_at=datetime.utcnow()
    )
    item.current_price_usd = bid_in.amount_usd
    item.winner_name = bid_in.bidder_name.strip()

    db.add(new_bid)
    db.commit()
    db.refresh(new_bid)
    db.refresh(item)
    return new_bid, None


def get_all_bids(db: Session, limit: int = 100) -> List[CarBid]:
    return db.query(CarBid).order_by(CarBid.created_at.desc()).limit(limit).all()


def add_comment(db: Session, car_id: int, comment_in: CommentCreate, user_id: Optional[int] = None) -> Tuple[Optional[CarComment], Optional[str]]:
    """Add a question / comment to a car lot."""
    item = db.query(CarAuctionItem).filter(CarAuctionItem.id == car_id).first()
    if not item:
        return None, "Avtomobil topilmadi."

    new_comment = CarComment(
        item_id=item.id,
        user_id=user_id or comment_in.user_id,
        author_name=comment_in.author_name.strip(),
        text=comment_in.text.strip(),
        created_at=datetime.utcnow()
    )
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment, None


def delete_comment(db: Session, comment_id: int) -> bool:
    comment = db.query(CarComment).filter(CarComment.id == comment_id).first()
    if not comment:
        return False
    db.delete(comment)
    db.commit()
    return True


def get_all_comments(db: Session, limit: int = 100) -> List[CarComment]:
    return db.query(CarComment).order_by(CarComment.created_at.desc()).limit(limit).all()


# ===================== SUPPORT TICKETS =====================

def create_support_ticket(db: Session, ticket_in: SupportCreate) -> SupportTicket:
    ticket = SupportTicket(
        user_name=ticket_in.user_name.strip(),
        phone=ticket_in.phone.strip(),
        subject=ticket_in.subject.strip(),
        message=ticket_in.message.strip(),
        status="open",
        created_at=datetime.utcnow()
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def get_support_tickets(db: Session) -> List[SupportTicket]:
    return db.query(SupportTicket).order_by(SupportTicket.created_at.desc()).all()


def update_support_status(db: Session, ticket_id: int, new_status: str) -> Optional[SupportTicket]:
    ticket = db.query(SupportTicket).filter(SupportTicket.id == ticket_id).first()
    if not ticket:
        return None
    ticket.status = new_status
    db.commit()
    db.refresh(ticket)
    return ticket


# ===================== STATS =====================

def get_stats(db: Session) -> dict:
    close_expired_cars(db)
    total_cars = db.query(func.count(CarAuctionItem.id)).scalar() or 0
    active_auctions = db.query(func.count(CarAuctionItem.id)).filter(CarAuctionItem.status == "active").scalar() or 0
    completed_auctions = db.query(func.count(CarAuctionItem.id)).filter(CarAuctionItem.status == "completed").scalar() or 0
    total_bids = db.query(func.count(CarBid.id)).scalar() or 0
    total_comments = db.query(func.count(CarComment.id)).scalar() or 0
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_volume_usd = db.query(func.sum(CarAuctionItem.current_price_usd)).filter(CarAuctionItem.status == "completed").scalar() or 0.0

    return {
        "total_cars": total_cars,
        "active_auctions": active_auctions,
        "completed_auctions": completed_auctions,
        "total_bids": total_bids,
        "total_users": total_users,
        "total_volume_usd": float(total_volume_usd),
        "total_comments": total_comments
    }


# ===================== SEEDING =====================

def seed_database(db: Session):
    """Seed initial admin user, sample registered users, and 20+ authentic cars."""
    # 1. Admin user
    admin_user = db.query(User).filter(User.phone == "+998901234567").first()
    if not admin_user:
        admin_user = User(
            first_name="Valiyev",
            last_name="Jahongir (Admin)",
            phone="+998901234567",
            password_hash=hash_password("admin123"),
            is_admin=True,
            balance_usd=500000.0,
            created_at=datetime.utcnow()
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)

    # 2. Sample regular user
    sample_user = db.query(User).filter(User.phone == "+998909876543").first()
    if not sample_user:
        sample_user = User(
            first_name="Xaitqulov",
            last_name="Baxtiyor",
            phone="+998909876543",
            password_hash=hash_password("user123"),
            is_admin=False,
            balance_usd=85000.0,
            created_at=datetime.utcnow()
        )
        db.add(sample_user)
        db.commit()
        db.refresh(sample_user)

    # 3. Cars
    count = db.query(func.count(CarAuctionItem.id)).scalar()
    if count == 0:
        cars_raw = get_cars_dataset()
        now = datetime.utcnow()
        bidders = [
            ("Valiyev Jahongir", admin_user.id),
            ("Xaitqulov Baxtiyor", sample_user.id),
            ("Otabek Qodirov", None),
            ("Sardor Mirzayev", None),
            ("Jasur Bek", None),
            ("Nodirbek Aliyev", None)
        ]

        for i, c in enumerate(cars_raw):
            duration_hours = c.get("duration_hours", 8)
            is_completed = (i % 6 == 3)
            if is_completed:
                end_time = now - timedelta(minutes=20 + (i * 3))
                status = "completed"
            else:
                end_time = now + timedelta(hours=duration_hours, minutes=(i * 11) % 60)
                status = "active"

            created_at = now - timedelta(hours=duration_hours + 1)
            item = CarAuctionItem(
                title=c["title"],
                brand=c["brand"],
                model_name=c["model_name"],
                year=c["year"],
                mileage_km=c["mileage_km"],
                transmission=c["transmission"],
                fuel_type=c["fuel_type"],
                city=c["city"],
                starting_price_usd=c["starting_price_usd"],
                current_price_usd=c["starting_price_usd"],
                min_increment_usd=c["min_increment_usd"],
                image_url=c["image_url"],
                badge=c["badge"],
                status=status,
                created_by=c["created_by"],
                end_time=end_time,
                created_at=created_at,
                description=c["description"]
            )
            db.add(item)
            db.commit()
            db.refresh(item)

            # Add sample comments
            for sc in c.get("sample_comments", []):
                comment = CarComment(
                    item_id=item.id,
                    user_id=admin_user.id if "Admin" in sc["author"] or "Valiyev" in sc["author"] else None,
                    author_name=sc["author"],
                    text=sc["text"],
                    created_at=created_at + timedelta(minutes=15)
                )
                db.add(comment)

            # Add sample bids
            bid_steps = (i % 4) + 1
            curr_p = item.starting_price_usd
            for b in range(bid_steps):
                step = item.min_increment_usd * (b + 1)
                bid_amt = item.starting_price_usd + step
                bidder_name, b_uid = bidders[(i + b) % len(bidders)]
                bid_obj = CarBid(
                    item_id=item.id,
                    user_id=b_uid,
                    bidder_name=bidder_name,
                    amount_usd=bid_amt,
                    created_at=created_at + timedelta(minutes=25 * (b + 1))
                )
                db.add(bid_obj)
                curr_p = bid_amt
                item.winner_name = bidder_name
            item.current_price_usd = curr_p
            db.commit()


# Backward compatibility alias
def seed_car_data(db: Session):
    seed_database(db)
