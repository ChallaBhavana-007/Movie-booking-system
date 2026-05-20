class Movie:

    movie_count = 0

    def __init__(
        self,
        movie_id,
        movie_name,
        genre,
        duration,
        language,
        rating
    ):

        self.movie_id = movie_id
        self.movie_name = movie_name
        self.genre = genre

        # Encapsulation
        self.__duration = duration

        self.language = language
        self.rating = rating

        Movie.movie_count += 1

    def display_details(self):

        print("\nMovie Details")
        print("ID:", self.movie_id)
        print("Name:", self.movie_name)
        print("Genre:", self.genre)
        print("Duration:",
              self.__duration)
        print("Language:",
              self.language)
        print("Rating:",
              self.rating)

    def get_duration(self):
        return self.__duration


# Polymorphism
class PremiumMovie(Movie):

    def display_details(self):

        print("\nPremium Movie")
        print("Movie:",
              self.movie_name)
        print("Rating:",
              self.rating)