import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from app.database import SessionLocal, engine, Base
from app.crud import seed_car_data
from app.models import CarAuctionItem, CarBid, CarComment
from sqlalchemy import func

# Drop and recreate tables cleanly
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

db = SessionLocal()
print("Seeding AvtoZor Car Auction database...")
seed_car_data(db)

count = db.query(func.count(CarAuctionItem.id)).scalar()
bids_count = db.query(func.count(CarBid.id)).scalar()
comments_count = db.query(func.count(CarComment.id)).scalar()
print(f"Success! Total Cars in DB: {count}, Total Bids: {bids_count}, Total Comments: {comments_count}")
db.close()
