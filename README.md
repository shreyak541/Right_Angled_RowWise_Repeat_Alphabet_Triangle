# Right_Angled_RowWise_Repeat_Alphabet_Triangle

This Python script prints a **right-angled triangle** using alphabets where each row contains repeated letters based on the row number.

---

## What Is a Right-Angled Alphabet Triangle?

A **right-angled alphabet triangle** is a pattern where:

- The right angle is at the **bottom-left corner**
- Each row prints **only one alphabet**
- The alphabet corresponds to the **row index**
  (`A` for row 1, `B` for row 2, ...)

**Example for n = 5:**
A
B B
C C C
D D D D
E E E E E


---

## How It Works

1. Prompts the user to enter the number of rows (`n`).
2. Uses ASCII values to determine the correct alphabet:
   - `chr(65)` → `A`
   - `chr(65 + i - 1)` → Row-based letter
3. Outer loop controls rows, inner loop prints repeated alphabets.

**Core Logic:**

```python
for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + i - 1), end=" ")
    print()
```

## How to Run

Save the file as right_angle_row_alphabet_triangle.py and run:

```bash
python right_angle_row_alphabet_triangle.py
```