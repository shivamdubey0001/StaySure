"""
analysis.py
-----------
This module handles the core analysis part of the project.
It will:
- Load dataset
- Calculate overall cancellation rate
- Show useful insights
"""

import pandas as pd


def run_analysis():
    print("\n📊 Running hotel booking cancellation analysis...\n")

    try:
        # Load dataset
        df = pd.read_csv("data/hotel_bookings.csv")

        # Check if required column exists
        if "is_canceled" not in df.columns:
            print("❌ Error: Dataset does not contain 'is_canceled' column.")
            return

        total_bookings = len(df)
        canceled_bookings = df["is_canceled"].sum()
        cancellation_rate = (canceled_bookings / total_bookings) * 100

        print(f"Total Bookings: {total_bookings}")
        print(f"Canceled Bookings: {canceled_bookings}")
        print(f"Overall Cancellation Rate: {cancellation_rate:.2f}%\n")

        # Extra insights (if columns exist)
        if "country" in df.columns:
            top_country = df[df["is_canceled"] == 1]["country"].mode()[0]
            print(f"🌍 Country with highest cancellations: {top_country}")

        if "lead_time" in df.columns:
            avg_lead_time = df[df["is_canceled"] == 1]["lead_time"].mean()
            print(f"⏳ Average lead time before cancellation: {avg_lead_time:.1f} days")

        if "total_nights" in df.columns:
            avg_stay = df[df["is_canceled"] == 1]["total_nights"].mean()
            print(f"🛏️ Average stay length (for canceled bookings): {avg_stay:.1f} nights")

        print("\n✅ Analysis complete.\n")

    except FileNotFoundError:
        print("❌ Error: Dataset file not found! Please make sure 'hotel_bookings.csv' exists inside 'data/' folder.\n")
    except pd.errors.EmptyDataError:
        print("❌ Error: Dataset is empty. Please check the file.\n")
    except Exception as e:
        print(f"⚠️ Unexpected error during analysis: {e}\n")
