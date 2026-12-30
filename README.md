# Octal to Decimal Conversion

## 📌 Overview
This Python project converts an Octal number (Base 8) into its equivalent Decimal number (Base 10).

It demonstrates the mathematical logic behind number system conversion using Python programming.

## 🎯 Objective
- Understand the Octal and Decimal number systems.
- Learn how to convert Base 8 into Base 10.
- Implement number conversion using Python.
- Improve mathematical and problem-solving skills.

## ⚙️ Conversion Logic

To convert an Octal number into Decimal, multiply each digit by the corresponding power of 8, starting from the rightmost digit with power 0.

**Formula:**

\[
Decimal = \sum_{i=0}^{n-1} d_i \times 8^i
\]

**Example:**

```text
Octal Number:  17

Calculation:
(1 × 8¹) + (7 × 8⁰)
= 8 + 7
= 15
```

**Output:**
```text
17 (Base 8) = 15 (Base 10)
```

## 🛠️ Technologies Used
- Python 3
- VS Code

## ▶️ How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd octal_to_decimal_conversion
```

3. Run the Python file:

```bash
python octal_to_decimal.py
```

## 📂 Project Structure

```text
octal_to_decimal_conversion/
│
├── README.md
└── octal_to_decimal.py
```

## 📚 Concepts Practiced
- Number System Conversion
- Octal Number System (Base 8)
- Decimal Number System (Base 10)
- Positional Number System
- Mathematical Operations
- Python Functions and Loops

## 👨‍💻 Author
Bhavesh Mahalle

**Learning Python | DSA | Problem Solving**
