"""
visualize.py
------------
This module handles all the visualization tasks.
It will generate graphs to help understand booking cancellation trends.
"""

import pandas as pd
import matplotlib.pyplot as plt


def show_graphs():
    print("\n📊 Preparing visualizations...\n")

    try:
        # Load dataset
        df = pd.read_csv("data/hotel_bookings.csv")

        # Basic check
        if "is_canceled" not in df.columns:
            print("❌ Error: Dataset does not contain 'is_canceled' column.")
            return

        # 1. Cancellation Distribution (Pie Chart)
        cancellation_counts = df["is_canceled"].value_counts()
        labels = ["Not Canceled", "Canceled"]

        plt.figure(figsize=(5, 5))
        plt.pie(cancellation_counts, labels=labels, autopct="%1.1f%%", startangle=90, colors=["#4CAF50", "#F44336"])
        plt.title("Overall Booking Cancellation Distribution")
        plt.show()

        # 2. Lead Time vs Cancellation (if column exists)
        if "lead_time" in df.columns:
            plt.figure(figsize=(7, 4))
            df[df["is_canceled"] == 1]["lead_time"].hist(bins=30, color="#FF9800")
            plt.xlabel("Lead Time (days)")
            plt.ylabel("Number of Cancellations")
            plt.title("Lead Time Distribution for Canceled Bookings")
            plt.show()

        # 3. Country-wise cancellations (if column exists)
        if "country" in df.columns:
            top_countries = df[df["is_canceled"] == 1]["country"].value_counts().head(5)
            plt.figure(figsize=(7, 4))
            top_countries.plot(kind="bar", color="#2196F3")
            plt.xlabel("Country")
            plt.ylabel("Cancellations")
            plt.title("Top 5 Countries with Highest Cancellations")
            plt.xticks(rotation=45)
            plt.show()

        print("\n✅ Graphs generated successfully!\n")

    except FileNotFoundError:
        print("❌ Error: Dataset file not found! Please make sure 'hotel_bookings.csv' exists inside 'data/' folder.\n")
    except pd.errors.EmptyDataError:
        print("❌ Error: Dataset is empty. Please check the file.\n")
    except Exception as e:
        print(f"⚠️ Unexpected error while generating graphs: {e}\n")
