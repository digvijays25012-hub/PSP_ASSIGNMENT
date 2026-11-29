# ==============================================================================
# Project: Departmental Book Lending & Library Tracker
# Course: Introduction to Python Programming
# Description: A beginner-friendly console-based library system to manage,
#              issue, return, and search books using standard Python concepts.
# ==============================================================================

# Global tuple to store fixed book availability statuses
STATUS_OPTIONS = ("Available", "Issued")

# Global filename for persistent CSV storage
CSV_FILENAME = "library_catalog.csv"

# Global dictionary to hold all book records in memory.
# Key: Book Code (String)
# Value: Dictionary containing title, author, status, and borrower
library_data = {}


def load_books_from_csv():
    """
    Reads records from the CSV file and populates the library_data dictionary.
    Demonstrates file handling (reading), string split/strip, and try-except-finally.
    """
    file_handle = None
    try:
        file_handle = open(CSV_FILENAME, "r")
        lines = file_handle.readlines()
        
        # Clear existing dictionary before loading
        library_data.clear()
        
        # Skip header row if file is not empty
        is_first_line = True
        for line in lines:
            if is_first_line:
                is_first_line = False
                continue
            
            cleaned_line = line.strip()
            # Skip empty lines
            if cleaned_line == "":
                continue
            
            # Split line by comma to get individual fields
            fields = cleaned_line.split(",")
            if len(fields) >= 5:
                book_code = fields[0].strip()
                title = fields[1].strip()
                author = fields[2].strip()
                status = fields[3].strip()
                borrower = fields[4].strip()
                
                # Store record in dictionary
                library_data[book_code] = {
                    "title": title,
                    "author": author,
                    "status": status,
                    "borrower": borrower
                }
                
    except FileNotFoundError:
        # If file does not exist initially, create it with a header
        save_books_to_csv()
    except Exception as error:
        print(f"Error while loading catalog: {error}")
    finally:
        # Guarantee that file is closed if it was opened
        if file_handle is not None:
            file_handle.close()


def save_books_to_csv():
    """
    Writes all records from the library_data dictionary back into the CSV file.
    Demonstrates file handling (writing), dictionary iteration, and try-except-finally.
    """
    file_handle = None
    try:
        file_handle = open(CSV_FILENAME, "w")
        # Write CSV header row
        file_handle.write("Book Code,Title,Author,Status,Borrower\n")
        
        # Iterate over dictionary and write each book record
        for book_code, details in library_data.items():
            row = f"{book_code},{details['title']},{details['author']},{details['status']},{details['borrower']}\n"
            file_handle.write(row)
    except Exception as error:
        print(f"Error while saving catalog: {error}")
    finally:
        # Guarantee that file is closed if it was opened
        if file_handle is not None:
            file_handle.close()


def register_new_book():
    """
    Registers a new book in the library system.
    Validates input fields, checks for duplicate book codes, and saves to CSV.
    """
    print("\n--- Register New Book ---")
    book_code = input("Enter Book Code / ISBN: ").strip()
    if book_code == "":
        print("Error: Book Code cannot be empty.")
        return

    # Check for duplicate book code in dictionary
    if book_code in library_data:
        print(f"Error: A book with code '{book_code}' already exists.")
        return

    title = input("Enter Book Title: ").strip()
    if title == "":
        print("Error: Book Title cannot be empty.")
        return

    author = input("Enter Author Name: ").strip()
    if author == "":
        print("Error: Author Name cannot be empty.")
        return

    # Add new book with default status "Available" (from tuple) and borrower "None"
    library_data[book_code] = {
        "title": title,
        "author": author,
        "status": STATUS_OPTIONS[0],
        "borrower": "None"
    }

    # Persist changes to CSV file
    save_books_to_csv()
    print(f"Success: Book '{title}' (Code: {book_code}) has been registered successfully!")


def view_all_books():
    """
    Displays all registered books in a tabular format.
    Shows an appropriate message if the library is empty.
    """
    print("\n--- Library Catalog ---")
    if len(library_data) == 0:
        print("No books found in the library catalog.")
        return

    print("-" * 85)
    print(f"{'Code':<10} | {'Title':<25} | {'Author':<20} | {'Status':<12} | {'Borrower':<12}")
    print("-" * 85)

    for book_code, details in library_data.items():
        print(f"{book_code:<10} | {details['title']:<25} | {details['author']:<20} | {details['status']:<12} | {details['borrower']:<12}")
    print("-" * 85)


def issue_book():
    """
    Issues an available book to a student.
    Validates existence, current status, and borrower name.
    """
    print("\n--- Issue Book ---")
    book_code = input("Enter Book Code to issue: ").strip()
    if book_code == "":
        print("Error: Book Code cannot be empty.")
        return

    # Check if book exists in dictionary
    if book_code not in library_data:
        print(f"Error: Book with code '{book_code}' not found.")
        return

    book = library_data[book_code]

    # Check if book is already issued
    if book["status"] == STATUS_OPTIONS[1]:
        print(f"Error: Book '{book['title']}' is already issued to {book['borrower']}.")
        return

    borrower_name = input("Enter Student / Borrower Name: ").strip()
    if borrower_name == "":
        print("Error: Borrower name cannot be empty.")
        return

    # Update status to Issued and set borrower name
    book["status"] = STATUS_OPTIONS[1]
    book["borrower"] = borrower_name

    save_books_to_csv()
    print(f"Success: Book '{book['title']}' has been issued to '{borrower_name}'.")


def return_book():
    """
    Returns an issued book back to the library.
    Validates existence and ensures book is currently issued before returning.
    """
    print("\n--- Return Book ---")
    book_code = input("Enter Book Code to return: ").strip()
    if book_code == "":
        print("Error: Book Code cannot be empty.")
        return

    # Check if book exists in dictionary
    if book_code not in library_data:
        print(f"Error: Book with code '{book_code}' not found.")
        return

    book = library_data[book_code]

    # Check if book is currently available (not issued)
    if book["status"] == STATUS_OPTIONS[0]:
        print(f"Error: Book '{book['title']}' is already available and has not been issued.")
        return

    previous_borrower = book["borrower"]
    # Reset status to Available and borrower to "None"
    book["status"] = STATUS_OPTIONS[0]
    book["borrower"] = "None"

    save_books_to_csv()
    print(f"Success: Book '{book['title']}' returned successfully from '{previous_borrower}'.")


def delete_book():
    """
    Deletes a book from the library catalog using its unique book code.
    Prompts the user for confirmation before deletion.
    """
    print("\n--- Delete Book ---")
    book_code = input("Enter Book Code to delete: ").strip()
    if book_code == "":
        print("Error: Book Code cannot be empty.")
        return

    # Check if book exists
    if book_code not in library_data:
        print(f"Error: Book with code '{book_code}' not found.")
        return

    book = library_data[book_code]
    confirm = input(f"Are you sure you want to delete '{book['title']}' (Code: {book_code})? (yes/no): ").strip().lower()

    if confirm == "yes":
        del library_data[book_code]
        save_books_to_csv()
        print(f"Success: Book '{book['title']}' (Code: {book_code}) has been deleted.")
    else:
        print("Deletion cancelled.")


def search_books():
    """
    Searches for books by matching a keyword against title or author name.
    Demonstrates list usage to collect matching items and string .lower() for case-insensitive matching.
    """
    print("\n--- Search Books ---")
    search_keyword = input("Enter search keyword (Title or Author): ").strip().lower()

    if search_keyword == "":
        print("Error: Search keyword cannot be empty.")
        return

    # Use a list to store matching book records
    matching_books = []

    for book_code, details in library_data.items():
        title_lower = details["title"].lower()
        author_lower = details["author"].lower()

        # Check for partial keyword match
        if search_keyword in title_lower or search_keyword in author_lower:
            # Append code and details to matching list
            matching_books.append((book_code, details))

    # Display results
    if len(matching_books) == 0:
        print(f"No books found matching '{search_keyword}'.")
    else:
        print(f"\nFound {len(matching_books)} matching book(s):")
        print("-" * 85)
        print(f"{'Code':<10} | {'Title':<25} | {'Author':<20} | {'Status':<12} | {'Borrower':<12}")
        print("-" * 85)
        for book_code, details in matching_books:
            print(f"{book_code:<10} | {details['title']:<25} | {details['author']:<20} | {details['status']:<12} | {details['borrower']:<12}")
        print("-" * 85)


def view_statistics():
    """
    Calculates and displays summary statistics of the library.
    Demonstrates set usage to track unique active borrowers.
    """
    print("\n--- Library Statistics ---")
    total_books = len(library_data)

    available_count = 0
    issued_count = 0
    # Use a set to collect unique active borrower names
    active_borrowers = set()

    for details in library_data.values():
        if details["status"] == STATUS_OPTIONS[0]:
            available_count += 1
        elif details["status"] == STATUS_OPTIONS[1]:
            issued_count += 1
            borrower = details["borrower"]
            if borrower != "None" and borrower != "":
                active_borrowers.add(borrower)

    print(f"Total Number of Books          : {total_books}")
    print(f"Available Books                : {available_count}")
    print(f"Issued Books                   : {issued_count}")
    print(f"Number of Unique Active Borrowers: {len(active_borrowers)}")

    if len(active_borrowers) > 0:
        print("Active Borrowers               : " + ", ".join(sorted(active_borrowers)))
    else:
        print("Active Borrowers               : None")


def main():
    """
    Main controller function that initializes the application and runs the interactive menu loop.
    Demonstrates while loop, try-except for input validation, and conditional branches.
    """
    # Load catalog from CSV at startup
    load_books_from_csv()

    while True:
        print("\n" + "=" * 40)
        print(" DEPARTMENTAL LIBRARY TRACKER")
        print("=" * 40)
        print("1. Register New Book")
        print("2. View All Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Search Books")
        print("7. View Library Statistics")
        print("8. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_new_book()
        elif choice == "2":
            view_all_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            search_books()
        elif choice == "7":
            view_statistics()
        elif choice == "8":
            print("\nThank you for using Departmental Library Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 8.")


# Entry point of the script
if __name__ == "__main__":
    main()
