import pandas as pd
from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "output" / "combined_members.csv"

df = pd.read_csv(file_path)

print("TOTAL RECORDS:", len(df))

print("\nRECORDS BY COUNTRY:")
print(df["COUNTRY"].value_counts())

print("\nMISSING MANDATORY MEMBER NAMES:")
print(df[df["MEMBER_NAME"].isna()])

print("\nDUPLICATE MEMBER NAMES:")
print(df[df.duplicated(subset=["MEMBER_NAME"], keep=False)])

print("\nMISSING ENROLLMENT DATES:")
print(df[df["ENROLLMENT_DATE"].isna()])

print("\nMISSING MEMBER IDs:")
print(df[df["MEMBER_ID"].isna()])

print("\nVALIDATION COMPLETED")