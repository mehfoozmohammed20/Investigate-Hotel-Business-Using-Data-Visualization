"""
Data Cleaning Script - Hotel Booking Cancellation Analysis
Investigate Hotel Business using Data Visualization

Reads the raw booking dataset, documents and resolves every data quality
issue found in profiling, and writes a cleaned CSV used by the dashboard.

Each decision below is justified in a comment so it can be explained
to a non-technical stakeholder (hotel manager) or a mentor/viva panel.
"""

import pandas as pd
import numpy as np

RAW_PATH = "hotel_bookings_data.csv"
CLEAN_PATH = "hotel_bookings_clean.csv"

MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]


def load_raw(path: str = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    report = {}
    df = df.copy()

    # 1. Duplicate rows
    # No booking ID column exists in this dataset, so an exact duplicate
    # across all 29 fields is treated as the same record entered twice.
    before = len(df)
    df = df.drop_duplicates()
    report["duplicates_removed"] = before - len(df)

    # 2. company / agent columns
    # company is 94.3% null, agent is 13.7% null. Mentor guidance: these
    # identify the booking intermediary (travel agency / corporate account),
    # not guest or stay behaviour, and are not needed to answer the three
    # business questions (hotel type popularity, stay duration vs
    # cancellation, lead time vs cancellation). Both are dropped rather
    # than imputed, since a filled-in agent/company ID would be fabricated.
    df = df.drop(columns=["company", "agent"])

    # 3. children
    # Only 4 missing values out of 119k rows. A missing child count on an
    # otherwise complete booking almost certainly means zero children were
    # part of that booking, so nulls are filled with 0.
    report["children_nulls_filled"] = int(df["children"].isna().sum())
    df["children"] = df["children"].fillna(0).astype(int)

    # 4. city
    # 488 missing values (0.4%). Left as an explicit "Unknown" category
    # rather than dropped, since city is not central to the three business
    # questions and dropping rows would lose otherwise valid booking data.
    report["city_nulls_filled"] = int(df["city"].isna().sum())
    df["city"] = df["city"].fillna("Unknown")

    # 5. meal - 'Undefined' category
    # 'Undefined' most plausibly means no meal package was selected, the
    # same real-world outcome as 'No Meal'. The two are merged so the meal
    # dimension reflects actual guest choice rather than a data-entry gap.
    report["meal_undefined_recoded"] = int((df["meal"] == "Undefined").sum())
    df["meal"] = df["meal"].replace("Undefined", "No Meal")

    # 6. adr anomalies
    # adr (average daily rate) has one negative value (-6.38), which is not
    # a valid price and is treated as a data entry error. Rows with adr < 0
    # are removed. adr = 0 is kept (comp/complimentary stays are real).
    neg_adr = int((df["adr"] < 0).sum())
    df = df[df["adr"] >= 0]
    report["negative_adr_removed"] = neg_adr

    # 7. zero-guest bookings
    # Rows where adults + children + babies = 0 describe a booking with no
    # guests at all, which cannot represent a real stay. These are removed
    # so they do not distort occupancy and cancellation calculations.
    zero_guests = df["adults"] + df["children"] + df["babies"] == 0
    report["zero_guest_rows_removed"] = int(zero_guests.sum())
    df = df[~zero_guests]

    # 8. Derived fields used throughout the dashboard
    df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_weekdays_nights"]
    # drop any booking left with 0 total nights after the above cleaning
    zero_nights = df["total_nights"] == 0
    report["zero_night_rows_removed"] = int(zero_nights.sum())
    df = df[~zero_nights]

    df["arrival_date_month"] = pd.Categorical(
        df["arrival_date_month"], categories=MONTH_ORDER, ordered=True
    )
    df["arrival_month_num"] = df["arrival_date_month"].cat.codes + 1

    def stay_bucket(n):
        if n <= 1:
            return "1 night"
        elif n <= 3:
            return "2-3 nights"
        elif n <= 7:
            return "4-7 nights"
        elif n <= 14:
            return "8-14 nights"
        else:
            return "15+ nights"

    df["stay_duration_bucket"] = df["total_nights"].apply(stay_bucket)
    stay_order = ["1 night", "2-3 nights", "4-7 nights", "8-14 nights", "15+ nights"]
    df["stay_duration_bucket"] = pd.Categorical(
        df["stay_duration_bucket"], categories=stay_order, ordered=True
    )

    def lead_bucket(n):
        if n <= 7:
            return "0-7 days"
        elif n <= 30:
            return "8-30 days"
        elif n <= 90:
            return "31-90 days"
        elif n <= 180:
            return "91-180 days"
        else:
            return "180+ days"

    df["lead_time_bucket"] = df["lead_time"].apply(lead_bucket)
    lead_order = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "180+ days"]
    df["lead_time_bucket"] = pd.Categorical(
        df["lead_time_bucket"], categories=lead_order, ordered=True
    )

    report["final_row_count"] = len(df)
    report["final_col_count"] = df.shape[1]

    return df, report


if __name__ == "__main__":
    raw = load_raw()
    print(f"Raw shape: {raw.shape}")
    cleaned, report = clean(raw)
    print(f"Clean shape: {cleaned.shape}")
    print("\nCleaning report:")
    for k, v in report.items():
        print(f"  {k}: {v}")
    cleaned.to_csv(CLEAN_PATH, index=False)
    print(f"\nSaved cleaned data to {CLEAN_PATH}")
