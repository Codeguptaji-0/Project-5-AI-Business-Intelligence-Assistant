import os
import random
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker, scoped_session

# Database Path Setup
DB_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DB_DIR, "enterprise_bi.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})
SessionLocal = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=engine))
Base = declarative_base()

class SalesRecord(Base):
    __tablename__ = "sales_records"
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(String(50), nullable=False)
    order_date = Column(String(20), nullable=False)
    customer_name = Column(String(100), nullable=False)
    segment = Column(String(50), nullable=False)
    region = Column(String(50), nullable=False)
    state = Column(String(50), nullable=False)
    category = Column(String(50), nullable=False)
    sub_category = Column(String(50), nullable=False)
    product_name = Column(String(200), nullable=False)
    sales = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    discount = Column(Float, nullable=False)
    profit = Column(Float, nullable=False)

def init_db():
    Base.metadata.create_all(bind=engine)
    print(f"[DATABASE] Enterprise BI Database initialized cleanly at '{DB_PATH}'.")

def seed_database(num_records=30000):
    init_db()
    session = SessionLocal()

    # Check if database already has records
    if session.query(SalesRecord).count() >= num_records:
        print(f"[DATABASE] Database already populated with {session.query(SalesRecord).count():,} records.")
        session.close()
        return

    print(f"[DATABASE] Generating & Seeding {num_records:,} enterprise records into SQLite database...")
    
    regions = {
        "West": ["California", "Washington", "Oregon"],
        "East": ["New York", "Pennsylvania", "Massachusetts"],
        "Central": ["Texas", "Illinois", "Ohio"],
        "South": ["Florida", "North Carolina", "Georgia"]
    }
    categories = {
        "Technology": ["Copiers", "Phones", "Accessories", "Machines"],
        "Furniture": ["Chairs", "Tables", "Bookcases", "Furnishings"],
        "Office Supplies": ["Paper", "Binders", "Storage", "Appliances", "Art"]
    }
    segments = ["Consumer", "Corporate", "Home Office"]

    random.seed(42)
    start_date = datetime(2023, 1, 1)

    records = []
    for i in range(num_records):
        dt = start_date + timedelta(days=random.randint(0, 1100))
        reg = random.choice(list(regions.keys()))
        state = random.choice(regions[reg])
        cat = random.choice(list(categories.keys()))
        subcat = random.choice(categories[cat])
        seg = random.choice(segments)

        price = round(random.uniform(10.0, 1200.0), 2)
        qty = random.randint(1, 10)
        disc = random.choice([0.0, 0.0, 0.1, 0.15, 0.2, 0.3, 0.4])
        
        gross = price * qty
        sales = round(gross * (1 - disc), 2)
        margin = -0.15 if subcat == "Tables" and disc >= 0.3 else random.uniform(0.12, 0.35)
        profit = round(sales * margin, 2)

        rec = SalesRecord(
            order_id=f"CA-{dt.year}-{100000 + i}",
            order_date=dt.strftime("%Y-%m-%d"),
            customer_name=f"Customer_{random.randint(100, 999)}",
            segment=seg,
            region=reg,
            state=state,
            category=cat,
            sub_category=subcat,
            product_name=f"{subcat} Enterprise Model {i%100}",
            sales=sales,
            quantity=qty,
            discount=disc,
            profit=profit
        )
        records.append(rec)

    session.bulk_save_objects(records)
    session.commit()

    # Also save raw CSV for file upload testing
    raw_dir = "Project 5/data/raw"
    os.makedirs(raw_dir, exist_ok=True)
    df = pd.DataFrame([{
        "Order ID": r.order_id,
        "Order Date": r.order_date,
        "Customer Name": r.customer_name,
        "Segment": r.segment,
        "Region": r.region,
        "State": r.state,
        "Category": r.category,
        "Sub-Category": r.sub_category,
        "Product Name": r.product_name,
        "Sales": r.sales,
        "Quantity": r.quantity,
        "Discount": r.discount,
        "Profit": r.profit
    } for r in records[:5000]])
    df.to_csv(os.path.join(raw_dir, "enterprise_bi_warehouse.csv"), index=False)

    print(f"[DATABASE] Successfully seeded {num_records:,} records into database and saved CSV export.")
    session.close()

def execute_raw_sql(sql_query):
    session = SessionLocal()
    try:
        # Enforce read-only SELECT security
        cleaned_sql = sql_query.strip()
        if not cleaned_sql.upper().startswith("SELECT") and not cleaned_sql.upper().startswith("WITH"):
            raise ValueError("Security Restriction: Only read-only SELECT queries are permitted.")

        result = session.execute(cleaned_sql)
        keys = result.keys()
        rows = result.fetchall()
        
        return {
            "columns": list(keys),
            "rows": [list(r) for r in rows],
            "row_count": len(rows)
        }
    except Exception as e:
        raise e
    finally:
        session.close()

if __name__ == "__main__":
    seed_database(30000)
