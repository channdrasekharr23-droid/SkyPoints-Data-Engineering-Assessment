import pandas as pd
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_FOLDER / "Data"
OUTPUT_FOLDER = PROJECT_FOLDER / "output"
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

usa = pd.read_csv(DATA_FOLDER / "USA.csv")
usa["Country"] = "USA"

india = pd.read_csv(DATA_FOLDER / "IND.csv")
india["Country"] = "IND"

australia = pd.read_excel(DATA_FOLDER / "AUS.xlsx")
australia["Country"] = "AUS"

usa = usa.rename(columns={
   "ID": "Member_ID",
   "Name": "Member_Name",
   "TierCode": "Tier_Code",
   "EnrollmentDate": "Enrollment_Date",
   "FlightDate": "Last_Flight_Date"
})

india = india.rename(columns={
   "ID": "Member_ID",
   "Name": "Member_Name",
   "TierCode": "Tier_Code",
   "EnrollmentDate": "Enrollment_Date",
   "Flight Date": "Last_Flight_Date"
})

australia = australia.rename(columns={
   "Unique ID": "Member_ID",
   "Member Name": "Member_Name",
   "Tier Type": "Tier_Code",
   "Date of Birth": "DOB",
   "Date of Enrollment": "Enrollment_Date",
   "Date of Flight": "Last_Flight_Date"
})

members = pd.concat(
   [usa, india, australia],
   ignore_index=True,
   sort=False
)
members["Source_System"] = "SkyPoints"

print("Total records:", len(members))
print(members.to_string(index=False))

members.to_csv(OUTPUT_FOLDER / "combined_members.csv", index=False)

# Read Australia source file
aus = pd.read_excel(DATA_FOLDER / "AUS.xlsx")

print("\nAUSTRALIA SOURCE COLUMNS:")
print(aus.columns.tolist())

print("\nAUSTRALIA SOURCE DATA:")
print(aus.head(10).to_string())

print("\nMISSING VALUES:")
print(aus.isnull().sum())



import pandas as pd
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent.parent / "Data"

# Read Australia Excel file
australia = pd.read_excel(DATA_FOLDER / "AUS.xlsx")

# Standardize column names
australia = australia.rename(columns={
    "Unique ID": "MEMBER_ID",
    "Member Name": "MEMBER_NAME",
    "Tier Type": "TIER_CODE",
    "Date of Birth": "DOB",
    "Date of Enrollment": "ENROLLMENT_DATE",
    "Date of Flight": "LAST_FLIGHT_DATE"
})

# Convert dates safely
date_columns = [
    "DOB",
    "ENROLLMENT_DATE",
    "LAST_FLIGHT_DATE"
]

for column in date_columns:
    australia[column] = pd.to_datetime(
        australia[column],
        format="mixed",
        errors="coerce"
    )

# Add country
australia["COUNTRY"] = "AUS"

# Calculate age
today = pd.Timestamp.today().normalize()

australia["AGE"] = (
    today.year - australia["DOB"].dt.year
    - (
        (today.month < australia["DOB"].dt.month)
        | (
            (today.month == australia["DOB"].dt.month)
            & (today.day < australia["DOB"].dt.day)
        )
    )
).where(australia["DOB"].notna())

# Calculate stale member flag
days_since_flight = (
    today - australia["LAST_FLIGHT_DATE"]
).dt.days

australia["STALE_MEMBER"] = days_since_flight.gt(90).where(
    australia["LAST_FLIGHT_DATE"].notna()
)

# Display transformed data
print(australia.to_string(index=False))

# Identify missing dates
print("\nMissing values:")
print(australia[date_columns].isnull().sum())


import pandas as pd
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent.parent / "Data"

# USA source
usa = pd.read_csv(DATA_FOLDER / "USA.csv")

print("\n========== USA DATA ==========")
print("Columns:", usa.columns.tolist())
print(usa.head(5).to_string(index=False))

# India source
india = pd.read_csv(DATA_FOLDER / "IND.csv")

print("\n========== INDIA DATA ==========")
print("Columns:", india.columns.tolist())
print(india.head(5).to_string(index=False))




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

# Derived columns
combined["AGE"] = combined["DOB"].apply(calculate_age)

combined["STALE_MEMBER"] = combined[
    "LAST_FLIGHT_DATE"
].apply(calculate_stale)

print("\nFINAL COMBINED DATA")
print(combined.to_string(index=False))

print("\nCOUNTRY COUNTS")
print(combined.groupby("COUNTRY").size())

print("\nMISSING VALUES")
print(combined.isnull().sum())

# Save transformed output
output_folder = DATA_FOLDER.parent / "output"
output_folder.mkdir(exist_ok=True)

combined.to_csv(
    output_folder / "combined_members.csv",
    index=False
)

print("\nCombined file created successfully!")
