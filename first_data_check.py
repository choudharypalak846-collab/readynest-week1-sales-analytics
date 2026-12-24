from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Sample_Superstore.csv"

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}\n"
            "Download Tableau Sample Superstore CSV and save it as data/Sample_Superstore.csv."
        )

    df = pd.read_csv(DATA_PATH)
    print("\n--- FIRST 5 ROWS ---")
    print(df.head().to_string(index=False))
    print("\n--- DATASET SHAPE ---")
    print(f"Rows: {df.shape[0]:,} | Columns: {df.shape[1]}")
    print("\n--- COLUMN DATA TYPES ---")
    print(df.dtypes.to_string())
    print("\n--- MISSING VALUES ---")
    print(df.isna().sum().to_string())
    print("\n--- DUPLICATE ROWS ---")
    print(f"Duplicate rows: {df.duplicated().sum():,}")
    print("\n--- NUMERIC SUMMARY ---")
    print(df.describe(include="number").round(2).to_string())

    # Parse dates if these columns exist.
    for col in ["Order Date", "Ship Date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Basic KPI checks; print only when source columns are available.
    print("\n--- BASIC KPIs ---")
    if "Sales" in df.columns:
        print(f"Total sales: {df['Sales'].sum():,.2f}")
    if "Profit" in df.columns:
        print(f"Total profit: {df['Profit'].sum():,.2f}")
    if "Order ID" in df.columns:
        print(f"Unique orders: {df['Order ID'].nunique():,}")
    if "Customer ID" in df.columns:
        print(f"Unique customers: {df['Customer ID'].nunique():,}")

    print("\n--- QUALITY CHECK NOTES ---")
    print("Review missing values and duplicate rows before deciding whether to remove anything.")
    print("Do not delete records automatically: first inspect which columns are affected.")

if __name__ == "__main__":
    main()
