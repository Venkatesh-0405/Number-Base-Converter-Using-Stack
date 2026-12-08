# Number Base Converter Using Stack

## Introduction
A menu-driven Python application that converts non-negative decimal integers to binary, octal and hexadecimal using a self-implemented Stack.

## Objective
Show how a stack (Last In, First Out) puts division remainders into the correct order.

## Features
- Decimal to binary, octal and hexadecimal
- View, search and undo conversion history
- Input validation

## Data Structure Used
Stack, written from scratch with a `top` variable and `push`, `pop`, `peek`, `is_empty` and `display`.

## Technologies Used
Python 3.8+ (standard library only), VS Code.

## How to Install and Run
Install Python from https://www.python.org/downloads/, open this folder in a terminal and run:
```
python main.py
```

## Sample Input and Output
```
===== NUMBER BASE CONVERTER =====
1. Convert Decimal to Binary (Base 2)
2. Convert Decimal to Octal (Base 8)
3. Convert Decimal to Hexadecimal (Base 16)
4. View Conversion History
5. Search Conversion History
6. Undo / Delete Last Conversion
7. Exit
Enter your choice: 1
Enter a non-negative decimal integer: 10
Result: 10 (Decimal) = 1010 (Binary)

===== NUMBER BASE CONVERTER =====
1. Convert Decimal to Binary (Base 2)
2. Convert Decimal to Octal (Base 8)
3. Convert Decimal to Hexadecimal (Base 16)
4. View Conversion History
5. Search Conversion History
6. Undo / Delete Last Conversion
7. Exit
Enter your choice: 7
Thank you for using Number Base Converter.
```

## Limitations
- History is lost when the program closes.
- Only non-negative whole numbers, up to 100 digits.
- Converts from decimal only.
- Console interface only.

## Project Folder Structure
```
Number-Base-Converter/
├── main.py
├── README.md
├── test_cases.md
├── requirements.txt
└── Project_Report.pdf
```
