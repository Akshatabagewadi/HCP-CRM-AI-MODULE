"""
Run once after the DB is created to populate sample HCPs so the search
box / demo has something to show:

    python seed_data.py
"""
from app.database import SessionLocal, Base, engine
from app import models

Base.metadata.create_all(bind=engine)

SAMPLE_HCPS = [
    {"name": "Dr. Aisha Kapoor", "specialty": "Cardiology", "hospital": "Apollo Hospital", "email": "aisha.kapoor@apollo.com", "phone": "9876543210", "location": "Bengaluru"},
    {"name": "Dr. Rohan Mehta", "specialty": "Oncology", "hospital": "Fortis Hospital", "email": "rohan.mehta@fortis.com", "phone": "9876543211", "location": "Mumbai"},
    {"name": "Dr. Sara Thomas", "specialty": "Endocrinology", "hospital": "Manipal Hospital", "email": "sara.thomas@manipal.com", "phone": "9876543212", "location": "Mysuru"},
    {"name": "Dr. Vikram Rao", "specialty": "Neurology", "hospital": "AIIMS", "email": "vikram.rao@aiims.edu", "phone": "9876543213", "location": "Delhi"},
    {"name": "Dr. Meera Nair", "specialty": "Pediatrics", "hospital": "Rainbow Children's Hospital", "email": "meera.nair@rainbow.com", "phone": "9876543214", "location": "Hyderabad"},
]

def run():
    db = SessionLocal()
    try:
        existing = db.query(models.HCP).count()
        if existing > 0:
            print(f"Skipping seed: {existing} HCP records already exist.")
            return
        for row in SAMPLE_HCPS:
            db.add(models.HCP(**row))
        db.commit()
        print(f"Seeded {len(SAMPLE_HCPS)} HCP records.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
