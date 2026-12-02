# Library Book Availability Search

# 1. Create a list containing at least six book titles
books = [
    "Python Programming",
    "Data Structures",
    "Computer Networks",
    "Operating System",
    "Database Management",
    "Artificial Intelligence"
]

# 2. Display all book titles using a loop
print("Library Book Titles:")
for book in books:
    print(book)

# 3. Accept a book title from the user and search for it
search_book = input("\nEnter the book title to search: ")

if search_book in books:
    print(search_book, "is available in the library.")
else:
    print(search_book, "is not available in the library.")

# 4. Sort the book titles in alphabetical order
books.sort()

print("\nBooks in alphabetical order:")
for book in books:
    print(book)

# 5. Accept a new book title and add it to the list
new_book = input("\nEnter a new book title to add: ")
books.append(new_book)

# 6. Display the total number of books after insertion
print("\nTotal number of books:", len(books))

print("Updated book list:")
for book in books:
    print(book)