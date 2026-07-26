# Python String Indexing & Slicing

A quick reference demo showing how string indexing and slicing work in Python, using a credit card number as the example.

## The Code

```python
credit_number = "1234-5678-1236"
print(credit_number[0])        # first character
print(credit_number[0:4])      # characters 0 to 3 (end index exclusive)
print(credit_number[5:9])      # characters 5 to 8
print(credit_number[5:])       # from index 5 to the end
print(credit_number[-1])       # last character (negative indexing)
print(credit_number[::3])      # every 3rd character

# get last four digits
last_digits = credit_number[-4:]
print(f"XXXX:XXXX:{last_digits}")

# reverse the string
credit_number = credit_number[::-1]
print(credit_number)
```

## Key Concepts

### Slice syntax: `[start:end:step]`
- **start** — index to begin at (inclusive). Defaults to `0` if omitted.
- **end** — index to stop before (**exclusive**). Defaults to end of string if omitted.
- **step** — how many characters to skip each time. Defaults to `1` if omitted.

### Positive indexing
Counts from the left, starting at `0`.

```
 1    2    3    4    -    5    6    7    8    -    1    2    3    6
 0    1    2    3    4    5    6    7    8    9   10   11   12   13
```

| Expression | Result | Explanation |
|---|---|---|
| `credit_number[0]` | `'1'` | Character at index 0 |
| `credit_number[0:4]` | `'1234'` | Indices 0–3 (4 is excluded) |
| `credit_number[5:9]` | `'5678'` | Indices 5–8 |
| `credit_number[5:]` | `'5678-1236'` | Index 5 to the end |

### Negative indexing
Counts from the right, starting at `-1` (the last character).

| Expression | Result | Explanation |
|---|---|---|
| `credit_number[-1]` | `'6'` | Last character |
| `credit_number[-4:]` | `'1236'` | Last four characters — handy for masking a card number |

### Step slicing
`credit_number[::3]` takes every 3rd character starting from index 0 (start and end omitted, so it uses the whole string):
```
indices used: 0, 3, 6, 9, 12
characters:   '1', '-', '8', '1', '3'
result:       '1-813'
```

### Reversing a string
`credit_number[::-1]` uses a step of `-1`, which walks the string backwards from the last character to the first — a common Python idiom for reversing strings, lists, or tuples.

## Practical Takeaway
The `[-4:]` slice pattern (`last_digits = credit_number[-4:]`) is a common real-world technique for **masking sensitive data**, e.g. displaying a credit card as `XXXX:XXXX:1236` instead of showing the full number.

## Sample Output

```
1
1234
5678
5678-1236
6
1-813
XXXX:XXXX:1236
6321-8765-4321
```