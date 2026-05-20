from database import get_connection
from datetime import date
from file_handler import (
    save_booking_receipt
)


class Booking:

    booking_count = 0

    def __init__(self):
        pass

    def view_movies(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT
            s.show_id,
            m.movie_name,
            m.genre,
            t.theater_name,
            s.show_date,
            s.show_time,
            s.price
        FROM shows s
        JOIN movies m
            ON s.movie_id =
            m.movie_id
        JOIN theaters t
            ON s.theater_id =
            t.theater_id
        ORDER BY movie_name
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        print("\n===== MOVIES =====")

        # Set
        genres = set()

        for row in rows:

            genres.add(
                row["genre"]
            )

            print(
                f"{row['show_id']} | "
                f"{row['movie_name']} | "
                f"{row['genre']} | "
                f"{row['theater_name']} | "
                f"{row['show_date']} | "
                f"{row['show_time']} | "
                f"₹{row['price']}"
            )

        print(
            "\nUnique Genres:",
            genres
        )

        connection.close()

    def book_ticket(self):

        try:

            connection = (
                get_connection()
            )

            cursor = (
                connection.cursor()
            )

            user_id = int(
                input(
                    "Enter User ID: "
                )
            )

            self.view_movies()

            show_id = int(
                input(
                    "\nEnter Show ID: "
                )
            )

            seats = int(
                input(
                    "Enter Seats: "
                )
            )

            cursor.execute(
                """
                SELECT price,
                movie_id
                FROM shows
                WHERE show_id = ?
                """,
                (show_id,)
            )

            show = (
                cursor.fetchone()
            )

            if show is None:
                raise KeyError(
                    "Invalid Show ID"
                )

            amount = (
                seats *
                show["price"]
            )

            today = str(
                date.today()
            )

            # Dictionary
            booking_details = {

                "user_id":
                user_id,

                "show_id":
                show_id,

                "seats":
                seats,

                "amount":
                amount
            }

            cursor.execute(
                """
                INSERT INTO
                bookings
                (
                    user_id,
                    show_id,
                    seats_booked,
                    booking_date,
                    total_amount
                )
                VALUES
                (?, ?, ?, ?, ?)
                """,

                (
                    booking_details[
                        "user_id"
                    ],

                    booking_details[
                        "show_id"
                    ],

                    booking_details[
                        "seats"
                    ],

                    today,

                    booking_details[
                        "amount"
                    ]
                )
            )

            booking_id = (
                cursor.lastrowid
            )

            payment_method = input(
                "Payment Method: "
            )

            cursor.execute(
                """
                INSERT INTO
                payments
                (
                    booking_id,
                    payment_method,
                    payment_status
                )
                VALUES
                (?, ?, ?)
                """,

                (
                    booking_id,
                    payment_method,
                    "Paid"
                )
            )

            connection.commit()

            # 2D LIST
            seat_matrix = [

                [0, 0, 0],
                [0, 0, 0],
                [0, 0, 0]

            ]

            seat_matrix[0][0] = 1

            print(
                "\nSeat Matrix:"
            )

            for row in (
                seat_matrix
            ):
                print(row)

            print(
                "\nTicket Booked!"
            )

            print(
                "Total Amount:",
                amount
            )

            save_booking_receipt({

                "booking_id":
                booking_id,

                "movie_name":
                show["movie_id"],

                "seats":
                seats,

                "amount":
                amount
            })

            Booking.booking_count += 1

            connection.close()

        except ValueError:
            print(
                "Enter valid number!"
            )

        except KeyError as error:
            print(error)

        except Exception as error:
            print(
                "Error:",
                error
            )

    def booking_history(self):

        connection = (
            get_connection()
        )

        cursor = (
            connection.cursor()
        )

        user_id = int(
            input(
                "Enter User ID: "
            )
        )

        query = """
        SELECT
            b.booking_id,
            m.movie_name,
            b.seats_booked,
            b.total_amount
        FROM bookings b
        JOIN shows s
            ON b.show_id =
            s.show_id
        JOIN movies m
            ON s.movie_id =
            m.movie_id
        WHERE b.user_id = ?
        """

        cursor.execute(
            query,
            (user_id,)
        )

        rows = cursor.fetchall()

        print(
            "\n===== HISTORY ====="
        )

        for row in rows:

            print(
                f"{row['booking_id']} | "
                f"{row['movie_name']} | "
                f"Seats: "
                f"{row['seats_booked']} | "
                f"₹"
                f"{row['total_amount']}"
            )

        connection.close()