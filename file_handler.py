def save_booking_receipt(data):

    try:

        with open(
            "booking_receipts.txt",
            "a"
        ) as file:

            file.write(
                f"Booking ID: "
                f"{data['booking_id']}\n"
            )

            file.write(
                f"Movie: "
                f"{data['movie_name']}\n"
            )

            file.write(
                f"Seats: "
                f"{data['seats']}\n"
            )

            file.write(
                f"Amount: ₹"
                f"{data['amount']}\n"
            )

            file.write(
                "-" * 30 + "\n"
            )

    except FileNotFoundError:
        print("File not found!")

    except Exception as error:
        print("Error:", error)


def read_receipts():

    try:

        with open(
            "booking_receipts.txt",
            "r"
        ) as file:

            content = file.read()

            print(
                "\n===== RECEIPTS ====="
            )

            print(content)

    except FileNotFoundError:
        print("No receipts found!")