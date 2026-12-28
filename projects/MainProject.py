# ==============================================================================
# IMPORTS: Bringing in Python's built-in toolkits before our code starts
# ==============================================================================
import json  # WHY: Lets us convert Python dictionaries into JSON text to save on disk.
import os  # WHY: Lets us check if a file already exists on your computer's hard drive.
from functools import reduce  # WHY: Imports 'reduce' to combine a list into a single value.


# ==============================================================================
# MODULE 1: VARIABLES, DATA TYPES, OPERATORS & STRINGS
# LINKAGE: These are the basic building blocks used inside every single function later.
# ==============================================================================
def module_1_basics():  # WHAT: Defines a reusable block of code for Module 1.
    print(
        "\n" + "=" * 50
    )  # WHAT: Prints a newline and repeats '=' 50 times as a visual divider.
    print(
        "📘 MODULE 1: VARIABLES, DATA TYPES & STRINGS"
    )  # WHAT: Displays the module title.
    print("=" * 50)  # WHAT: Prints the bottom divider line.

    # --- 1. Variables & Data Types ---
    student_name = "Aarav"  # WHAT: Stores text (str). WHY: Holds names/labels.
    age = 21  # WHAT: Stores a whole number (int). WHY: Used for counting/ages.
    cgpa = 8.75  # WHAT: Stores a decimal (float). WHY: Used for money/scores.
    is_enrolled = (
        True  # WHAT: Stores True/False (bool). WHY: Used for yes/no logic.
    )

    # WHAT: f-string injects variables directly inside {} and type() reveals their data type.
    print(
        f"Data Types -> Name: {type(student_name)}, Age: {type(age)}, CGPA: {type(cgpa)}"
    )

    # --- 2. Type Conversion (Casting) ---
    age_str = str(
        age
    )  # WHAT: Converts integer 21 into string "21". WHY: Needed when joining numbers with text.
    rounded_cgpa = int(
        cgpa
    )  # WHAT: Converts float 8.75 into integer 8 (drops decimal).
    print(
        f"Type Casting -> Age as string: '{age_str}', CGPA truncated to int: {rounded_cgpa}"
    )

    # --- 3. String Manipulation & Slicing ---
    course = "Python Full Course"  # WHAT: Creates a string variable.
    print(f"Original String: '{course}'")  # WHAT: Prints the raw string.
    # WHAT: .upper() capitalizes everything; [0:6] slices characters from index 0 up to 5.
    print(
        f"Uppercase: {course.upper()} | Sliced (first 6 chars): {course[0:6]}"
    )
    # WHAT: [::-1] steps backwards through the string to reverse it.
    print(f"Reversed String using slicing [::-1]: {course[::-1]}")

    # --- 4. Operators ---
    a, b = (
        15,
        4,
    )  # WHAT: Tuple unpacking—assigns 15 to 'a' and 4 to 'b' in one line.
    # WHAT: + adds, // divides and drops decimals, % gives remainder, ** calculates power (15^4).
    print(
        f"Operators on {a} and {b} -> Add: {a+b}, Floor Div: {a//b}, Remainder: {a%b}, Power: {a**b}"
    )


# ==============================================================================
# MODULE 2: CONDITIONALS & LOOPS (INCLUDING PATTERN QUESTIONS)
# LINKAGE: Conditionals & loops power the menus and transaction checks in Module 8.
# ==============================================================================
def module_2_control_flow():  # WHAT: Defines Module 2 function.
    print("\n" + "=" * 50)  # WHAT: Header formatting.
    print("🔄 MODULE 2: IF-ELSE CONDITIONS & LOOPS")  # WHAT: Title.
    print("=" * 50)  # WHAT: Header formatting.

    # --- 1. If-Elif-Else Decision Making ---
    score = 82  # WHAT: Sets a test score to evaluate.
    if score >= 90:  # WHAT: Checks first condition (is score 90 or above?).
        grade = "A+"  # WHAT: Runs only if the 'if' above is True.
    elif (
        score >= 75
    ):  # WHAT: 'Else If'—checked only if the first 'if' was False.
        grade = "A"  # WHAT: Runs because 82 >= 75 is True.
    elif score >= 50:  # WHAT: Next fallback check.
        grade = "B"  # WHAT: Skipped because an earlier condition already matched.
    else:  # WHAT: Default fallback if ALL conditions above were False.
        grade = "Fail"  # WHAT: Assigns Fail.
    print(
        f"Conditionals -> Score: {score} earns Grade: {grade}"
    )  # WHAT: Outputs final decision.

    # --- 2. While Loop (Runs as long as a condition remains True) ---
    print(
        "\nWhile Loop Countdown:", end=" "
    )  # WHAT: end=" " keeps next print on the same line.
    count = 3  # WHAT: Initializes loop counter variable.
    while (
        count > 0
    ):  # WHAT: Keeps repeating the indented block while count is above 0.
        print(count, end=" -> ")  # WHAT: Prints current count.
        count -= 1  # WHY: Decrements count by 1; without this, the loop would run forever!
    print("Go!")  # WHAT: Runs after the while loop finishes.

    # --- 3. For Loop & Classic Star Pattern Question ---
    print(
        "\nFor Loop Pattern (Right-Angled Triangle):"
    )  # WHAT: Section label.
    rows = 4  # WHAT: Defines total height of the triangle.
    for i in range(
        1, rows + 1
    ):  # WHAT: Loops 'i' through 1, 2, 3, 4 (stops before 5).
        print(
            "  " + "* " * i
        )  # WHAT: Multiplies the string "* " by 'i' to print growing rows of stars.


# ==============================================================================
# MODULE 3: FUNCTIONS & VARIABLE SCOPE
# LINKAGE: Shows how data moves in (parameters) and out (return) of functions.
# ==============================================================================
global_platform = (
    "Sheryians AI School"  # WHAT: Global variable—accessible anywhere in this file.
)


def calculate_discount(
    price, discount_percent=10
):  # WHAT: Defines function; discount_percent defaults to 10 if omitted.
    local_discount = (
        price * discount_percent
    ) / 100  # WHAT: Local variable—exists ONLY inside this function.
    return (
        price - local_discount
    )  # WHAT: Sends the calculated result back to whoever called the function.


def module_3_functions():  # WHAT: Defines Module 3 demo function.
    print("\n" + "=" * 50)  # WHAT: Header formatting.
    print("⚙️ MODULE 3: FUNCTIONS & SCOPE")  # WHAT: Title.
    print("=" * 50)  # WHAT: Header formatting.

    print(
        f"Global Variable accessible everywhere: {global_platform}"
    )  # WHAT: Reads the global variable.
    # WHAT: Calls calculate_discount with 1 argument; uses default 10% discount.
    print(
        f"Function with default arg (10% off 1000): ₹{calculate_discount(1000)}"
    )
    # WHAT: Calls calculate_discount with 2 arguments; overrides default with 25%.
    print(
        f"Function with custom arg (25% off 1000): ₹{calculate_discount(1000, 25)}"
    )


# ==============================================================================
# MODULE 4: DATA STRUCTURES (LIST, TUPLE, SET, DICTIONARY)
# LINKAGE: Dictionaries are used in Module 8 to store and look up bank accounts by ID.
# ==============================================================================
def module_4_data_structures():  # WHAT: Defines Module 4 function.
    print("\n" + "=" * 50)  # WHAT: Header formatting.
    print("🗂️ MODULE 4: DATA STRUCTURES")  # WHAT: Title.
    print("=" * 50)  # WHAT: Header formatting.

    # --- 1. List: Ordered, changeable (mutable), allows duplicates ---
    skills = ["Python", "SQL", "Git"]  # WHAT: Creates a list using [].
    skills.append("Data Analysis")  # WHAT: Adds a new item to the end of the list.
    print(f"List (Mutable): {skills}")  # WHAT: Prints updated list.

    # --- 2. Tuple: Ordered, unchangeable (immutable) ---
    coordinates = (
        19.0760,
        72.8777,
    )  # WHAT: Creates a tuple using (). WHY: Protects fixed data from accidental edits.
    print(f"Tuple (Immutable): {coordinates}")  # WHAT: Prints tuple.

    # --- 3. Set: Unordered, automatically deletes duplicate items ---
    raw_ids = [101, 102, 102, 103, 101]  # WHAT: A list containing duplicate IDs.
    unique_ids = set(
        raw_ids
    )  # WHAT: Converts list to a set, stripping duplicates.
    print(
        f"Set (Unique items from {raw_ids}): {unique_ids}"
    )  # WHAT: Prints unique IDs.

    # --- 4. Dictionary: Key-Value pairs for instant lookups ---
    student = {  # WHAT: Creates a dictionary using {key: value}.
        "name": "Priya",
        "role": "Data Analyst",
        "experience_years": 2,
    }
    student["city"] = "Pune"  # WHAT: Adds a new key-value pair to the dictionary.
    # WHAT: Accesses values directly using their keys inside square brackets [].
    print(
        f"Dictionary (Key-Value): {student['name']} works as a {student['role']} in {student['city']}"
    )


# ==============================================================================
# MODULE 5: EXCEPTION HANDLING & FILE HANDLING
# LINKAGE: Prevents crashes on bad input and persists data to files (used in Module 8).
# ==============================================================================
def module_5_files_and_exceptions():  # WHAT: Defines Module 5 function.
    print("\n" + "=" * 50)  # WHAT: Header formatting.
    print("🛡️ MODULE 5: EXCEPTION & FILE HANDLING")  # WHAT: Title.
    print("=" * 50)  # WHAT: Header formatting.

    # --- 1. Exception Handling ---
    print("Testing Division by Zero Protection:")  # WHAT: Status message.
    try:  # WHAT: Tells Python "try running this risky code, and catch errors if it fails."
        numerator = 50  # WHAT: Sets numerator.
        denominator = 0  # WHAT: Sets denominator to 0 (which normally crashes Python).
        result = numerator / denominator  # WHAT: Triggers a ZeroDivisionError.
    except (
        ZeroDivisionError
    ) as e:  # WHAT: Catches the specific crash and stores error info in 'e'.
        print(
