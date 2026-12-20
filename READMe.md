# SkyPoints Loyalty Data Engineering Assessment

## Project Overview
This project implements a data pipeline for processing airline loyalty member profiles and redemption transactions using Python and Snowflake.

## Technologies
- Python
- Pandas
- Snowflake SQL
- JSON processing
- Git and GitHub

## Project Architecture
1. **Source files:** USA, India, and Australia member data.
2. **Python transformation:** Standardizes country-specific source formats.
3. **Raw layer:** Stores incoming member and redemption data.
4. **Staging layer:** Applies transformations and derives Age and Stale_Member.
5. **Curated layer:** Separates member records by country.
6. **Redemption processing:** Parses JSON using Snowflake FLATTEN.
7. **Data validation:** Checks mandatory fields, duplicate keys, and invalid dates.

## Sample Results
- Total member records: 9
- USA: 3
- India: 3
- Australia: 3
- Redemption transactions: 2 sample transactions.
- Cross-country name conflict: Mike (USA and Australia).

## Important Data Quality Findings
- Member IDs are reused across countries.
- COUNTRY + MEMBER_ID is unique in the current sample.
- Mike appears in two countries and requires investigation.
- Python validation identified 1 missing or invalid enrollment date.
- Snowflake staging previously reported 3 missing enrollment dates; this discrepancy requires reconciliation.
- A reliable source update timestamp is required for latest-record-wins processing.

## Python Execution

Run the transformation:

`python Python/transform_country_data.py`

Run the validation:

`python Python/validate_country_data.py`

## Snowflake Database

Database: `SKYPOINTS_DB`

Schemas:
- RAW
- STAGING
- CURATED
- PUBLIC (currently contains the sample redemption raw table)

Note: Some demo tables currently reside in different schemas. A consistent production schema layout is a future improvement.

## Limitations and Future Improvements
- Obtain authoritative source update timestamps for latest-record-wins processing.
- Use a globally unique member key for redemption joins.
- Investigate missing and invalid source dates.
- Standardize raw table locations across schemas.
- Implement incremental and scalable ingestion for production volumes.
- Add automated testing and pipeline monitoring.
