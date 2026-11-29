# Departmental Book Lending & Library Tracker

A beginner-friendly, console-based library tracking application developed using core Python concepts. Designed specifically for university department libraries to register books, issue and return titles, search by keywords, view live statistics, and persist all records across sessions using a clean CSV file.

---

## 1. Project Overview

The **Departmental Book Lending & Library Tracker** provides an intuitive, menu-driven interface for departmental administrators and students. It tracks book inventory, prevents duplicate records, manages student borrowing, and ensures data is preserved even after closing the program.

The project strictly adheres to introductory, procedural Python programming standards:
- **No Object-Oriented Programming (OOP) / Classes**
- **No external third-party libraries (no pandas, etc.)**
- **No complex databases or external APIs**
- **Clean procedural code structured into self-contained functions**

---

## 2. Project Directory Structure

```text
Departmental_Library_Tracker/
│
├── main.py               # Main application source code with menu loop and logic
├── library_catalog.csv   # Persistent CSV storage file
└── README.md             # Project documentation, guides, and viva questions
```

---

## 3. How to Run the Project

### Prerequisites
- Python 3.6 or newer installed on your machine.
- Verify your Python installation in terminal:
  ```bash
  python3 --version
  ```

### Execution Steps
1. Open your terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd Departmental_Library_Tracker
   ```
3. Run the application:
   ```bash
   python3 main.py
   ```
   *(On Windows, you can also run `python main.py`)*

---

## 4. Key Features & Menu Operations

1. **Register New Book:**
   - Prompts for unique Book Code / ISBN, Book Title, and Author Name.
   - Prevents duplicate book codes.
   - Sets the default availability status to `"Available"` and borrower to `"None"`.
   - Saves new records immediately to `library_catalog.csv`.

2. **View All Books:**
   - Displays all registered books in a clean, formatted table.
   - Shows Book Code, Title, Author, Status, and Current Borrower.
   - Displays a helpful message if no books exist in the catalog.

3. **Issue Book:**
   - Prompts for the book code and validates that the book exists.
   - Checks if the book is already issued; if so, displays an error with the current borrower's name.
   - Prompts for the student/borrower's name and changes status to `"Issued"`.
   - Saves updates immediately to the CSV file.

4. **Return Book:**
   - Prompts for the book code and validates existence.
   - Checks if the book is currently marked as `"Available"`; if so, warns the user that it was not issued.
   - Resets status to `"Available"` and borrower to `"None"`.
   - Saves updates immediately to the CSV file.

5. **Delete Book:**
   - Prompts for the book code and validates existence.
   - Requests user confirmation (`yes`/`no`) before deleting to prevent accidental removal.
   - Removes the book and updates the CSV file.

6. **Search Books:**
   - Allows searching across both Book Titles and Author Names using a single keyword.
   - Performs case-insensitive matching using `.lower()`.
   - Supports partial keyword matching (e.g., `"py"` finds `"Python Programming"`).
   - Displays matching results in a neat table.

7. **View Library Statistics:**
   - Displays the total number of registered books.
   - Displays counts of available and issued books.
   - Uses a Python `set` to compute and display the number of unique active borrowers.

8. **Exit:**
   - Displays a farewell message and exits the program cleanly.

---

## 5. Implementation of Mandatory Python Concepts

| Python Concept | Where and How It Is Used in This Project |
| :--- | :--- |
| **Dictionaries** | Used as the primary in-memory database (`library_data`). Keys are unique `book_code` strings, and values are inner dictionaries containing `{"title": ..., "author": ..., "status": ..., "borrower": ...}`. |
| **Sets** | Used in `view_statistics()` to collect active student borrower names. Sets automatically eliminate duplicates, allowing the system to calculate the exact number of unique active borrowers. |
| **Tuples** | A fixed tuple `STATUS_OPTIONS = ("Available", "Issued")` is declared at the module level to represent immutable status values and prevent typo errors. |
| **Strings** | `.strip()` removes leading/trailing whitespaces from user input; `.lower()` handles case-insensitive menu selections, confirmation responses, and keyword searches; `.split(",")` parses CSV rows. |
| **Lists** | Used in `search_books()` (`matching_books = []`) to store and iterate over filtered search results. Also returned by `.readlines()` during file loading. |
| **Functions** | Every operational task has its own modular function (`register_new_book()`, `view_all_books()`, `issue_book()`, `return_book()`, `delete_book()`, `search_books()`, `view_statistics()`, `load_books_from_csv()`, `save_books_to_csv()`, and `main()`). |
| **Loops** | A `while True` loop keeps the application active and displays the main menu until the user selects option `8` (Exit). `for` loops iterate over lines in files and records in dictionaries. |
| **Conditional Statements** | `if`, `elif`, and `else` statements route menu choices, check book existence, validate non-empty inputs, and check book statuses. |
| **File Handling** | Uses standard Python file I/O (`open(CSV_FILENAME, "r")` and `open(CSV_FILENAME, "w")`) to read from and write to `library_catalog.csv`. |
| **Exception Handling** | `try-except-finally` blocks handle missing files (`FileNotFoundError`), unexpected file access errors, and guarantee that open file handles are properly closed in `finally`. |

---

## 6. Detailed Explanation of Each Function

### `load_books_from_csv()`
- **Purpose:** Loads catalog data from `library_catalog.csv` into memory when the program starts.
- **Workflow:** Opens the file in read mode (`"r"`), reads all lines, skips the header row, strips each line, splits columns by comma (`,`), and populates `library_data`.
- **Error Handling:** If `library_catalog.csv` does not exist (`FileNotFoundError`), it calls `save_books_to_csv()` to create a blank file with headers without crashing. A `finally` block ensures the file handle is closed.

### `save_books_to_csv()`
- **Purpose:** Saves the current in-memory dictionary to `library_catalog.csv`.
- **Workflow:** Opens the file in write mode (`"w"`), writes the CSV header row (`Book Code,Title,Author,Status,Borrower\n`), and iterates through `library_data` writing each row.
- **Error Handling:** Uses `try-except-finally` to catch write errors and close the file stream.

### `register_new_book()`
- **Purpose:** Adds a new book to the library.
- **Workflow:** Takes input for book code, title, and author. Validates that none of the inputs are empty and verifies that the book code is not already in `library_data`. Sets default status to `"Available"` and borrower to `"None"`. Calls `save_books_to_csv()`.

### `view_all_books()`
- **Purpose:** Lists all books currently in the catalog.
- **Workflow:** Checks if `library_data` is empty. If empty, prints a notification. Otherwise, prints a formatted table using string formatting with aligned columns.

### `issue_book()`
- **Purpose:** Issues an available book to a student.
- **Workflow:** Prompts for the book code. Validates that the book exists and is not currently issued. Prompts for the student's name, sets status to `"Issued"`, updates the borrower field, and saves changes to CSV.

### `return_book()`
- **Purpose:** Returns an issued book.
- **Workflow:** Prompts for book code. Verifies the book exists and is currently issued. Resets status to `"Available"` and borrower to `"None"`. Saves changes to CSV.

### `delete_book()`
- **Purpose:** Permanently deletes a book record from the catalog.
- **Workflow:** Prompts for book code. Verifies that the book exists. Prompts the user with `(yes/no)` for safety. If confirmed, deletes the key from `library_data` using `del` and updates the CSV.

### `search_books()`
- **Purpose:** Searches for books matching a keyword in title or author.
- **Workflow:** Converts input to lowercase via `.lower()`. Loops through all books and checks `if search_keyword in title.lower() or search_keyword in author.lower()`. Collects matches into a list and prints them in a formatted table.

### `view_statistics()`
- **Purpose:** Provides summary metrics of library inventory and borrowing activity.
- **Workflow:** Counts total books, available books, and issued books. Adds active borrower names into a `set` to remove duplicates and displays the unique borrower count and names.

### `main()`
- **Purpose:** Application entry point and menu controller.
- **Workflow:** Calls `load_books_from_csv()` once at launch, displays the main menu inside a `while True` loop, processes the selected choice using `if-elif-else`, and exits gracefully when chosen.

---

## 7. Sample Terminal Session

```text
========================================
 DEPARTMENTAL LIBRARY TRACKER
========================================
1. Register New Book
2. View All Books
3. Issue Book
4. Return Book
5. Delete Book
6. Search Books
7. View Library Statistics
8. Exit
========================================
Enter your choice: 2

--- Library Catalog ---
-------------------------------------------------------------------------------------
Code       | Title                     | Author               | Status       | Borrower    
-------------------------------------------------------------------------------------
CS101      | Python Programming        | John Zelle           | Available    | None        
CS102      | Clean Code                | Robert C. Martin     | Issued       | Alice Smith 
CS103      | Introduction to Algorithms | Thomas Cormen        | Available    | None        
-------------------------------------------------------------------------------------

========================================
 DEPARTMENTAL LIBRARY TRACKER
========================================
...
Enter your choice: 3

--- Issue Book ---
Enter Book Code to issue: CS101
Enter Student / Borrower Name: Bob Brown
Success: Book 'Python Programming' has been issued to 'Bob Brown'.

========================================
 DEPARTMENTAL LIBRARY TRACKER
========================================
...
Enter your choice: 7

--- Library Statistics ---
Total Number of Books          : 3
Available Books                : 1
Issued Books                   : 2
Number of Unique Active Borrowers: 2
Active Borrowers               : Alice Smith, Bob Brown

========================================
 DEPARTMENTAL LIBRARY TRACKER
========================================
...
Enter your choice: 8

Thank you for using Departmental Library Tracker. Goodbye!
```

---

## 8. University Viva / Oral Exam Questions & Answers

**Q1: Why did you choose a Dictionary to store the book records in memory?**
> **Answer:** A dictionary provides key-value mapping. By using the unique `book_code` as the key, we achieve fast lookups to check if a book exists or is a duplicate, which is much more efficient and cleaner than scanning through an unindexed list every time.

**Q2: What is the purpose of using a Set in the `view_statistics()` function?**
> **Answer:** A set only stores unique elements. If a single student borrows multiple books, adding their name to a list would count them multiple times. Adding them to a set automatically filters out duplicates, giving the exact count of unique active borrowers.

**Q3: Why is a Tuple used for `STATUS_OPTIONS` instead of a List?**
> **Answer:** Tuples are immutable (cannot be changed after definition). Since library statuses are constant (`"Available"` and `"Issued"`), a tuple prevents accidental modification of status values throughout the program's execution.

**Q4: How does data persistence work in this project?**
> **Answer:** Data persistence is achieved using `library_catalog.csv`. When the application starts, `load_books_from_csv()` reads existing records into memory. Whenever any record is added, issued, returned, or deleted, `save_books_to_csv()` immediately overwrites the CSV file with the updated records.

**Q5: What happens if `library_catalog.csv` does not exist when the program runs?**
> **Answer:** The `load_books_from_csv()` function catches the `FileNotFoundError` using a `try-except` block. Instead of crashing, it invokes `save_books_to_csv()`, creating a new CSV file with the standard header row.

**Q6: Why did you use `.strip()` and `.lower()` on user inputs?**
> **Answer:** `.strip()` eliminates accidental leading and trailing whitespace that users might type. `.lower()` enables case-insensitive comparisons, so searching for `"python"`, `"Python"`, or `"PYTHON"` yields the same result.

**Q7: Why is the `finally` block important in your file handling?**
> **Answer:** The `finally` block is guaranteed to execute whether an exception occurs or not. It ensures that open file resources are properly closed, preventing file locking and memory leaks.
# PSP_ASSIGNMENT
