
# Departmental Book Lending & Library Tracker

status = ("Available", "Issued")
file_name = "library_catalog.csv"

books = {}


# 1. Load Books
def load_books():

    file = None

    try:
        file = open(file_name, "r")

        lines = file.readlines()

        for line in lines[1:]:

            data = line.strip().split(",")

            if len(data) == 5:

                code = data[0]

                books[code] = {
                    "title": data[1],
                    "author": data[2],
                    "status": data[3],
                    "borrower": data[4]
                }

    except FileNotFoundError:
        save_books()

    except Exception as e:
        print("Error:", e)

    finally:
        if file is not None:
            file.close()


# 2. Save Books
def save_books():

    file = None

    try:
        file = open(file_name, "w")

        file.write("Code,Title,Author,Status,Borrower\n")

        for code, book in books.items():

            file.write(
                code + "," +
                book["title"] + "," +
                book["author"] + "," +
                book["status"] + "," +
                book["borrower"] + "\n"
            )

    except Exception as e:
        print("Error:", e)

    finally:
        if file is not None:
            file.close()


# 3. Add Book
def add_book():

    code = input("Enter Book Code: ").strip()

    if code in books:
        print("Book already exists.")
        return

    title = input("Enter Title: ").strip()
    author = input("Enter Author: ").strip()

    books[code] = {
        "title": title,
        "author": author,
        "status": status[0],
        "borrower": ""
    }

    save_books()

    print("Book added successfully!")


# 4. View Books
def view_books():

    if len(books) == 0:
        print("No books found.")
        return

    for code, book in books.items():

        print("\nBook Code:", code)
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", book["status"])
        print("Borrower:", book["borrower"])


# 5. Issue Book
def issue_book():

    code = input("Enter Book Code: ").strip()

    if code not in books:
        print("Book not found.")
        return

    if books[code]["status"] == status[1]:
        print("Book already issued.")
        return

    borrower = input("Enter Student Name: ").strip()

    books[code]["status"] = status[1]
    books[code]["borrower"] = borrower

    save_books()

    print("Book issued successfully!")


# 6. Return Book
def return_book():

    code = input("Enter Book Code: ").strip()

    if code not in books:
        print("Book not found.")
        return

    books[code]["status"] = status[0]
    books[code]["borrower"] = ""

    save_books()

    print("Book returned successfully!")


# 7. Delete Book
def delete_book():

    code = input("Enter Book Code: ").strip()

    if code in books:

        del books[code]

        save_books()

        print("Book deleted successfully!")

    else:
        print("Book not found.")


# 8. Search Book
def search_books():

    keyword = input("Enter Title or Author: ").lower()

    found = []

    for code, book in books.items():

        if keyword in book["title"].lower() or keyword in book["author"].lower():
            found.append(code)

    if len(found) == 0:
        print("Book not found.")

    else:
        for code in found:

            print("Book Code:", code)
            print("Title:", books[code]["title"])
            print("Author:", books[code]["author"])
            print("Status:", books[code]["status"])


# 9. Statistics
def statistics():

    available = 0
    issued = 0
    borrowers = []

    for book in books.values():

        if book["status"] == status[0]:
            available += 1

        else:
            issued += 1

            if book["borrower"] not in borrowers:
                borrowers.append(book["borrower"])

    print("Total Books:", len(books))
    print("Available Books:", available)
    print("Issued Books:", issued)
    print("Active Borrowers:", len(borrowers))


# 10. Main Menu
def main():

    load_books()

    while True:

        print("\n===== DEPARTMENTAL LIBRARY =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Search Book")
        print("7. Statistics")
        print("8. Exit")

        try:

            choice = int(input("Enter Choice: "))

            if choice == 1:
                add_book()

            elif choice == 2:
                view_books()

            elif choice == 3:
                issue_book()

            elif choice == 4:
                return_book()

            elif choice == 5:
                delete_book()

            elif choice == 6:
                search_books()

            elif choice == 7:
                statistics()

            elif choice == 8:
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a number.")

        except Exception as e:
            print("Error:", e)

