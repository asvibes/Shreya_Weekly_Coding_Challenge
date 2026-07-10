class BorrowLimitExceeded(Exception):
    pass

class Member:
    def __init__(self, member_id, name, membership_type):
        self.member_id = member_id
        self.name = name
        self.membership_type = membership_type
        self.__borrowed_books = 0  

    def get_borrowed_books(self):
        return self.__borrowed_books

    def set_borrowed_books(self, books):
        self.__borrowed_books = books

    def borrow_book(self, books):
        pass

    def return_book(self, books):
        if books > self.get_borrowed_books():
            print("Cannot return more books than borrowed.")
        else:
            self.set_borrowed_books(self.get_borrowed_books() - books)

    def display_details(self):
        pass

class RegularMember(Member):

    MAX_LIMIT = 3

    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Regular")

    def borrow_book(self, books):
        if books > self.MAX_LIMIT:
            raise BorrowLimitExceeded(
                "Regular Member can borrow a maximum of 3 books."
            )
        self.set_borrowed_books(books)

    def display_details(self):
        print("----------------------------------------")
        print(f"Member ID        : {self.member_id}")
        print(f"Name             : {self.name}")
        print(f"Membership Type  : {self.membership_type}")
        print(f"Books Borrowed   : {self.get_borrowed_books()}")
        print(f"Remaining Limit  : {self.MAX_LIMIT - self.get_borrowed_books()}")

class PremiumMember(Member):

    MAX_LIMIT = 10

    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Premium")

    def borrow_book(self, books):
        if books > self.MAX_LIMIT:
            raise BorrowLimitExceeded(
                "Premium Member can borrow a maximum of 10 books."
            )
        self.set_borrowed_books(books)

    def display_details(self):
        print("----------------------------------------")
        print(f"Member ID        : {self.member_id}")
        print(f"Name             : {self.name}")
        print(f"Membership Type  : {self.membership_type}")
        print(f"Books Borrowed   : {self.get_borrowed_books()}")
        print(f"Remaining Limit  : {self.MAX_LIMIT - self.get_borrowed_books()}")

members = []

n = int(input("Enter number of members: "))

for i in range(n):
    print(f"\nMember {i+1}")

    member_id = input("Member ID: ")
    name = input("Name: ")
    membership = input("Membership Type (Regular/Premium): ")

    if membership.lower() == "regular":
        member = RegularMember(member_id, name)
    else:
        member = PremiumMember(member_id, name)

    borrow = int(input("Books to Borrow: "))

    try:
        member.borrow_book(borrow)

        if membership.lower() == "premium":
            ret = int(input("Books to Return: "))
            member.return_book(ret)

    except BorrowLimitExceeded as e:
        print("\nBorrowLimitExceeded:", e)

    members.append(member)


print("\n----------- MEMBER DETAILS -----------")


for member in members:
    member.display_details()