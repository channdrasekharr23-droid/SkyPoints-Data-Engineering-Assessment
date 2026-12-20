import pandas as pd
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent.parent / "Data"

def calculate_age(dob):
    if pd.isna(dob):
        return None

    today = pd.Timestamp.today().normalize()

    return (
        today.year - dob.year
        - ((today.month, today.day) < (dob.month, dob.day))
    )


def calculate_stale(last_flight):
    if pd.isna(last_flight):
        return None

    today = pd.Timestamp.today().normalize()

    return (today - last_flight).days > 90


# ---------------- USA ----------------

usa = pd.read_csv(DATA_FOLDER / "USA.csv")

usa = usa.rename(columns={
    "ID": "MEMBER_ID",
    "Name": "MEMBER_NAME",
    "TierCode": "TIER_CODE",
    "EnrollmentDate": "ENROLLMENT_DATE",
    "FlightDate": "LAST_FLIGHT_DATE"
})

# USA dates: MDDYYYY or MMDDYYYY
for col in ["ENROLLMENT_DATE", "LAST_FLIGHT_DATE"]:
    usa[col] = pd.to_datetime(
        usa[col].astype("string").str.strip(),
        format="%m%d%Y",
        errors="coerce"
    )

usa["DOB"] = pd.NaT
usa["INDIVIDUAL_OR_CORPORATE"] = None
usa["COUNTRY"] = "USA"


# ---------------- INDIA ----------------

india = pd.read_csv(DATA_FOLDER / "IND.csv")

india = india.rename(columns={
    "ID": "MEMBER_ID",
    "Name": "MEMBER_NAME",
    "TierCode": "TIER_CODE",
    "EnrollmentDate": "ENROLLMENT_DATE",
    "Flight Date": "LAST_FLIGHT_DATE",
    "DOB": "DOB",
    "Individual or Corporate": "INDIVIDUAL_OR_CORPORATE"
})

for col in ["DOB", "ENROLLMENT_DATE", "LAST_FLIGHT_DATE"]:
    india[col] = pd.to_datetime(
        india[col],
        format="mixed",
        errors="coerce"
    )

india["COUNTRY"] = "IND"


# ---------------- AUSTRALIA ----------------

australia = pd.read_excel(DATA_FOLDER / "AUS.xlsx")

australia = australia.rename(columns={
    "Unique ID": "MEMBER_ID",
    "Member Name": "MEMBER_NAME",
    "Tier Type": "TIER_CODE",
    "Date of Birth": "DOB",
    "Date of Enrollment": "ENROLLMENT_DATE",
    "Date of Flight": "LAST_FLIGHT_DATE"
})

for col in ["DOB", "ENROLLMENT_DATE", "LAST_FLIGHT_DATE"]:
    australia[col] = pd.to_datetime(
        australia[col],
        format="mixed",
        errors="coerce"
    )

australia["INDIVIDUAL_OR_CORPORATE"] = None
australia["COUNTRY"] = "AUS"


# ---------------- COMBINE DATA ----------------

common_columns = [
    "MEMBER_ID",
    "MEMBER_NAME",
    "TIER_CODE",
    "ENROLLMENT_DATE",
    "LAST_FLIGHT_DATE",
    "DOB",
    "COUNTRY",
    "INDIVIDUAL_OR_CORPORATE"
]

combined = pd.concat(
    [
        usa[common_columns],
        india[common_columns],
        australia[common_columns]
    ],
    ignore_index=True
)

today = pd.Timestamp.today().normalize()
combined["AGE"] = combined["DOB"].apply(calculate_age)
combined["STALE_MEMBER"] = combined["LAST_FLIGHT_DATE"].apply(calculate_stale)

print(combined.to_string(index=False))

output_folder = DATA_FOLDER.parent / "output"
output_folder.mkdir(parents=True, exist_ok=True)
output_path = output_folder / "combined_members.csv"
combined.to_csv(output_path, index=False)

print(f"\nSaved {len(combined)} records to {output_path}")