import sqlite3
import pandas as pd
from datasets import load_dataset

def clean_cols(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize headers into clean, lowercase SQL-compliant column names."""
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^\w]", "", regex=True)
    )
    return df

def convert_institutions():
    print("⏳ Processing Institutions dataset...")
    try:
        ds = load_dataset("Mahadih534/Institutional-Information-of-Bangladesh", split="train")
        df = pd.DataFrame(ds)
    except Exception:
        df = pd.read_csv("https://huggingface.co/datasets/Mahadih534/Institutional-Information-of-Bangladesh/raw/main/institutions.csv")
    
    df = clean_cols(df)
    conn = sqlite3.connect("institutions.db")
    df.to_sql("institutions", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()
    print(" Institutions saved to institutions.db (Table: institutions)")

def convert_hospitals():
    print("⏳ Processing Hospitals dataset...")
    try:
        ds = load_dataset("Mahadih534/all-bangladeshi-hospitals", split="train")
        df = pd.DataFrame(ds)
    except Exception:
        df = pd.read_csv("https://huggingface.co/datasets/Mahadih534/all-bangladeshi-hospitals/raw/main/hospitals.csv")
    
    df = clean_cols(df)
    conn = sqlite3.connect("hospitals.db")
    df.to_sql("hospitals", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()
    print(" Hospitals saved to hospitals.db (Table: hospitals)")

def convert_restaurants():
    print("⏳ Processing Restaurants dataset...")
    try:
        ds = load_dataset("Mahadih534/Bangladeshi-Restaurant-Data", split="train")
        df = pd.DataFrame(ds)
    except Exception:
        df = pd.read_csv("https://huggingface.co/datasets/Mahadih534/Bangladeshi-Restaurant-Data/raw/main/restaurants.csv")
    
    df = clean_cols(df)
    conn = sqlite3.connect("restaurants.db")
    df.to_sql("restaurants", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()
    print(" Restaurants saved to restaurants.db (Table: restaurants)")

if __name__ == "__main__":
    convert_institutions()
    convert_hospitals()
    convert_restaurants()
    print(" All SQLite databases successfully initialized.")