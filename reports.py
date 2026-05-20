from database import get_connection


class Report:

    def total_revenue(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT
            SUM(total_amount)
            AS revenue
        FROM bookings
        """

        cursor.execute(query)

        result = cursor.fetchone()

        print(
            "\n===== TOTAL REVENUE ====="
        )

        print(
            "Revenue: ₹",
            result["revenue"]
        )

        connection.close()

    def movie_revenue_report(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT
            m.movie_name,

            CAST(
                SUM(
                    b.total_amount
                )
                AS REAL
            ) AS revenue

        FROM bookings b

        JOIN shows s
            ON b.show_id =
            s.show_id

        JOIN movies m
            ON s.movie_id =
            m.movie_id

        GROUP BY
            m.movie_name

        HAVING
            revenue > 0

        ORDER BY
            revenue DESC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        print(
            "\n===== MOVIE REVENUE REPORT ====="
        )

        for row in rows:

            print(
                row["movie_name"],
                "- ₹",
                row["revenue"]
            )

        connection.close()

    def booking_status(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT
            booking_id,
            payment_method,

            CASE

            WHEN
            payment_status =
            'Paid'

            THEN
            'Confirmed'

            ELSE
            'Pending'

            END
            AS status

        FROM payments
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        print(
            "\n===== BOOKING STATUS ====="
        )

        for row in rows:

            print(
                row["booking_id"],
                "|",
                row["payment_method"],
                "|",
                row["status"]
            )

        connection.close()

    def monthly_bookings(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT

        strftime(
            '%m',
            booking_date
        ) AS month,

        COUNT(*)
        AS bookings

        FROM bookings

        GROUP BY
        month
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        print(
            "\n===== MONTHLY BOOKINGS ====="
        )

        for row in rows:

            print(
                "Month:",
                row["month"],
                "| Bookings:",
                row["bookings"]
            )

        connection.close()

    def highest_spending_customer(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT
        name

        FROM users

        WHERE user_id =

        (
            SELECT
            user_id

            FROM bookings

            GROUP BY
            user_id

            ORDER BY
            SUM(total_amount)
            DESC

            LIMIT 1
        )
        """

        cursor.execute(query)

        result = cursor.fetchone()

        print(
            "\n===== TOP CUSTOMER ====="
        )

        if result:
            print(result["name"])
        else:
            print("No bookings")

        connection.close()

    def booking_summary(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT *
        FROM booking_summary
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        print(
            "\n===== BOOKING SUMMARY ====="
        )

        for row in rows:

            print(
                row["booking_id"],
                "|",
                row["name"],
                "|",
                row["movie_name"],
                "|",
                row["theater_name"],
                "|",
                row["show_date"],
                "|",
                row["show_time"]
            )

        connection.close()

    def average_rating(self):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT

        CAST(
            AVG(rating)
            AS REAL
        )

        AS avg_rating

        FROM movies
        """

        cursor.execute(query)

        result = cursor.fetchone()

        print(
            "\n===== AVERAGE RATING ====="
        )

        print(
            result["avg_rating"]
        )

        connection.close()