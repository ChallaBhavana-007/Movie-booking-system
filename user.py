class Person:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def display_person(self):
        print("Name:", self.name)
        print("Phone:", self.phone)


# Inheritance
class User(Person):

    user_count = 0

    def __init__(
        self,
        user_id,
        name,
        email,
        phone
    ):

        super().__init__(name, phone)

        self.user_id = user_id
        self.email = email

        User.user_count += 1

    def display_user(self):

        print("\nUser Details")
        print("User ID:", self.user_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)