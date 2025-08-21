"""
StaySure - Smart Hotel Booking Cancellation Analyzer
----------------------------------------------------
This is the entry point of the project.
Here we will connect everything together:
- Load dataset
- Run analysis
- Show visualization
"""

import sys
from analysis import run_analysis
from visualize import show_graphs


def welcome_message():
    print("=" * 50)
    print("   Welcome to StaySure – Hotel Cancellation Analyzer   ")
    print("=" * 50)
    print("This tool helps you understand booking cancellation trends.\n")


def menu():
    print("Choose an option:")
    print("1. Run cancellation analysis")
    print("2. Show graphs/visualizations")
    print("3. Exit")


def main():
    welcome_message()

    while True:
        try:
            menu()
            choice = input("\nEnter your choice (1-3): ").strip()

            if choice == "1":
                run_analysis()   # call analysis function
            elif choice == "2":
                show_graphs()    # call visualization function
            elif choice == "3":
                print("\nThank you for using StaySure! Goodbye 👋")
                sys.exit(0)
            else:
                print("❌ Invalid input! Please choose between 1-3.\n")

        except KeyboardInterrupt:
            print("\n\n⚠️ Program interrupted by user. Exiting safely...")
            sys.exit(0)
        except Exception as e:
            print(f"\n⚠️ An unexpected error occurred: {e}")
            print("Don't worry, program is still running.\n")


if __name__ == "__main__":
    main()
