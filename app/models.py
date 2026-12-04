from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    phone = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    is_admin = Column(Boolean, default=False)
    balance_usd = Column(Float, default=100000.0)  # Virtual balance for bidding
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    bids = relationship("CarBid", back_populates="user", cascade="all, delete-orphan")
    comments = relationship("CarComment", back_populates="user", cascade="all, delete-orphan")


class CarAuctionItem(Base):
    __tablename__ = "car_auction_items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    brand = Column(String(100), nullable=False, index=True)      # Chevrolet, BYD, Kia, Hyundai, Toyota...
    model_name = Column(String(100), nullable=False, index=True) # Cobalt, Tracker 2, Malibu 2, Song Plus...
    year = Column(Integer, nullable=False, index=True)           # 2018, 2022, 2024
    mileage_km = Column(Integer, default=0)                      # 45000 km
    transmission = Column(String(50), default="Avtomat")         # Avtomat, Mexanik
    fuel_type = Column(String(50), default="Benzin")             # Benzin, Elektr, Gibrid, Gaz/Benzin
    city = Column(String(100), default="Toshkent")               # Toshkent, Samarqand, Farg'ona...
    
    starting_price_usd = Column(Float, nullable=False)           # in USD (e.g. 10500 $)
    current_price_usd = Column(Float, nullable=False)            # in USD
    min_increment_usd = Column(Float, default=100.0)             # in USD (e.g. 100 $ or 200 $)
    
    image_url = Column(String(500), nullable=True)
    badge = Column(String(50), default="PRO")                    # PRO, PLUS, TOP, ELEKTR, KUN TAKLIFI
    status = Column(String(50), default="active", index=True)    # active, completed, cancelled
    winner_name = Column(String(100), nullable=True)
    created_by = Column(String(100), default="Avtosalon")
    end_time = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    description = Column(Text, nullable=True)

    # Relationships
    bids = relationship("CarBid", back_populates="item", cascade="all, delete-orphan", order_by="desc(CarBid.created_at)")
    comments = relationship("CarComment", back_populates="item", cascade="all, delete-orphan", order_by="desc(CarComment.created_at)")


class CarBid(Base):
    __tablename__ = "car_bids"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("car_auction_items.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    bidder_name = Column(String(100), nullable=False)
    amount_usd = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    item = relationship("CarAuctionItem", back_populates="bids")
    user = relationship("User", back_populates="bids")


class CarComment(Base):
    __tablename__ = "car_comments"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("car_auction_items.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    author_name = Column(String(100), nullable=False)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    item = relationship("CarAuctionItem", back_populates="comments")
    user = relationship("User", back_populates="comments")


class SupportTicket(Base):
    __tablename__ = "support_tickets"

    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(100), nullable=False)
    phone = Column(String(50), nullable=False)
    subject = Column(String(150), default="Auksion bo'yicha savol")
    message = Column(Text, nullable=False)
    status = Column(String(50), default="open")  # open, in_progress, resolved
    created_at = Column(DateTime, default=datetime.utcnow)
