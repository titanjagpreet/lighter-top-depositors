import os
import pandas as pd
from dune_client.client import DuneClient
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("DUNE_API_KEY")

if not API_KEY:
    raise ValueError("DUNE_API_KEY is missing in your .env file")

dune = DuneClient(API_KEY)
QUERY_ID = 5253868

def fetch_results(query_id):
    result = dune.get_latest_result(query_id)
    if result is None:
        raise ValueError("No result returned. Query may not have been run.")
    return result.result.rows

rows = fetch_results(QUERY_ID)
df = pd.DataFrame(rows)

expected_cols = ["Distinct_Depositors", "Deposit_Amount", "last_date"]
for col in expected_cols:
    if col not in df.columns:
        raise ValueError(f"Column '{col}' missing. Found columns: {df.columns.tolist()}")

df.rename(columns={
    "Distinct_Depositors": "address",
    "Deposit_Amount": "deposit_amount",
    "last_date": "last_deposit_date"
}, inplace=True)

df["address"] = df["address"].astype(str).str.strip()
df["deposit_amount"] = pd.to_numeric(df["deposit_amount"], errors="coerce").fillna(0)

df_sorted = df.sort_values(by="deposit_amount", ascending=False).head(5000)
df_sorted.reset_index(drop=True, inplace=True)

output_name = "top_5000_lighter_depositors.csv"
df_sorted.to_csv(output_name, index=True, encoding="utf-8")

print("CSV successfully created:", output_name)