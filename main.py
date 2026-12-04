from models import Book, DVD, LibraryItem, Magazine, Member


book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Science Monthly", 2, 42)
dvd = DVD("Planet Earth", 3, 120)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

print("1. Borrowing and handling errors")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.borrow(book)
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.borrow(dvd)
except ValueError as error:
    print("Could not borrow:", error)

try:
    alice.borrow(dvd)
    print("Alice borrowed:", dvd.describe())
except ValueError as error:
    print("Could not borrow:", error)

try:
    alice.return_item(magazine)
except ValueError as error:
    print("Could not return:", error)

print("\n2. Polymorphic late fees (3 days)")
items = [book, magazine, dvd]
for item in items:
    print(
        item.describe(),
        f"-> late fee for 3 days: Rs {item.late_fee(3)}",
    )

print("\n3. Returning items")
for member, item in [(alice, book), (bob, magazine), (alice, dvd)]:
    try:
        fee = member.return_item(item, days_late=3)
        print(
            f'{member.name} returned "{item.title}". '
            f"Late fee: Rs {fee}. Available: {item.is_available()}"
        )
    except ValueError as error:
        print("Could not return:", error)

print("\n4. Encapsulation")
try:
    print(book.__available)
except AttributeError:
    print("book.__available raises AttributeError outside the class.")
print("Read availability through is_available():", book.is_available())
print("Alice's borrowed titles:", alice.borrowed_titles())

print("\nTotal items created:", LibraryItem.total_items)
