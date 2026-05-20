from booking import Booking
from reports import Report
from file_handler import read_receipts


booking = Booking()
report = Report()


def menu():

    while True:

        print("\n")
        print("=" * 50)
        print("MOVIE BOOKING SYSTEM")
        print("=" * 50)

        print("1. View Movies")
        print("2. Book Ticket")
        print("3. Booking History")
        print("4. Total Revenue")
        print("5. Movie Revenue Report")
        print("6. Booking Status")
        print("7. Monthly Bookings")
        print("8. Highest Spending Customer")
        print("9. Booking Summary")
        print("10. Average Rating")
        print("11. Read Receipts")
        print("0. Exit")

        choice = input(
            "\nEnter Choice: "
        )

        if choice == "1":
            booking.view_movies()

        elif choice == "2":
            booking.book_ticket()

        elif choice == "3":
            booking.booking_history()

        elif choice == "4":
            report.total_revenue()

        elif choice == "5":
            report.movie_revenue_report()

        elif choice == "6":
            report.booking_status()

        elif choice == "7":
            report.monthly_bookings()

        elif choice == "8":
            report.highest_spending_customer()

        elif choice == "9":
            report.booking_summary()

        elif choice == "10":
            report.average_rating()

        elif choice == "11":
            read_receipts()

        elif choice == "0":
            print("Thank You!")
            break

        else:
            print(
                "Invalid Choice!"
            )


menu()