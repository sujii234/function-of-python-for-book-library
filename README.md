📚 Library Program in Python

A simple command-line Python program that welcomes users, allows them to choose whether to continue or exit, and provides brief summaries of selected books.

🧠 Features

Greets the user upon running.

Gives an option to continue or exit.

Displays a menu of books to choose from.

Prints a short summary of the selected book.

Encourages exploration of different books through a simple text interface.

🧩 File Overview

File: library.py

Functions:
1. run()

Displays two options:

1: Continue to book selection

2: Exit the program

Depending on the user input, it either calls the book() function or exits with a “thank you” message.

2. book()

Displays a list of books:

The Psychology of Money — by Morgan Housel

All Men Are Mortal — by Simone de Beauvoir

Book 3 (Placeholder)

Book 4 (Placeholder)

The user inputs a number, and the program prints a short description of the chosen book.
After showing Book 2’s summary, it automatically returns to the main menu.

🖥️ How to Run

Make sure you have Python 3.x installed on your system.

Save the file as library.py.

Open a terminal or command prompt in the file directory.

Run the program with:

python library.py


Follow the on-screen instructions.

⚙️ Example Output
welcome
press 1 for continue
press 2 for exit
press number to continue and exit : 1
press 1 for book1 : psychology of money
press 2 for book2 : man is mortal
press 3 for book3
press 4 for book4
enter book number to continue: 1
The Psychology of Money by Morgan Housel argues that financial success...

🧾 Notes

You can expand the book list by adding more conditions in the book() function.

To improve usability, you may later include:

Exception handling for invalid inputs.

A loop to keep the program running until the user exits.

📄 License

This project is open-source and free to use for educational or learning purposes.
