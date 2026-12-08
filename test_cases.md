# Test Cases

Keys are typed in order; each run ends with `7` (Exit).

| No. | Test | Keys typed | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC01 | Binary: 0 | 1, 0 | 0 (Binary) | Result: 0 (Decimal) = 0 (Binary) | Pass |
| TC02 | Binary: 1 | 1, 1 | 1 (Binary) | Result: 1 (Decimal) = 1 (Binary) | Pass |
| TC03 | Binary: 10 | 1, 10 | 1010 (Binary) | Result: 10 (Decimal) = 1010 (Binary) | Pass |
| TC04 | Binary: 255 | 1, 255 | 11111111 (Binary) | Result: 255 (Decimal) = 11111111 (Binary) | Pass |
| TC05 | Octal: 8 | 2, 8 | 10 (Octal) | Result: 8 (Decimal) = 10 (Octal) | Pass |
| TC06 | Octal: 64 | 2, 64 | 100 (Octal) | Result: 64 (Decimal) = 100 (Octal) | Pass |
| TC07 | Octal: 125 | 2, 125 | 175 (Octal) | Result: 125 (Decimal) = 175 (Octal) | Pass |
| TC08 | Hexadecimal: 15 | 3, 15 | F (Hexadecimal) | Result: 15 (Decimal) = F (Hexadecimal) | Pass |
| TC09 | Hexadecimal: 255 | 3, 255 | FF (Hexadecimal) | Result: 255 (Decimal) = FF (Hexadecimal) | Pass |
| TC10 | Hexadecimal: 4096 | 3, 4096 | 1000 (Hexadecimal) | Result: 4096 (Decimal) = 1000 (Hexadecimal) | Pass |
| TC11 | Hexadecimal: 48879 | 3, 48879 | BEEF (Hexadecimal) | Result: 48879 (Decimal) = BEEF (Hexadecimal) | Pass |
| TC12 | Invalid menu choice | 9 | Invalid choice. Please enter a number from 1 to 7. | Invalid choice. Please enter a number from 1 to 7. | Pass |
| TC13 | Empty number | 1, (Enter) | Invalid input: Number cannot be empty. | Invalid input: Number cannot be empty. | Pass |
| TC14 | Negative number | 1, -5 | Invalid input: Negative numbers are not allowed. | Invalid input: Negative numbers are not allowed. | Pass |
| TC15 | Decimal fraction | 1, 2.5 | Invalid input: Enter digits 0-9 only. | Invalid input: Enter digits 0-9 only. | Pass |
| TC16 | Letters | 1, abc | Invalid input: Enter digits 0-9 only. | Invalid input: Enter digits 0-9 only. | Pass |
| TC17 | Too long | 1, (101 nines) | Invalid input: Maximum 100 digits allowed. | Invalid input: Maximum 100 digits allowed. | Pass |
| TC18 | View empty history | 4 | History is empty. | History is empty. | Pass |
| TC19 | Search empty history | 5 | History is empty. Nothing to search. | History is empty. Nothing to search. | Pass |
| TC20 | Undo empty history | 6 | History is empty. Nothing to delete. | History is empty. Nothing to delete. | Pass |
| TC21 | View history | 1, 10, 3, 255, 4 | 2. 255 (Decimal) = FF (Hexadecimal) | 2. 255 (Decimal) = FF (Hexadecimal) | Pass |
| TC22 | Search found | 1, 10, 3, 255, 5, 10 | 10 (Decimal) = 1010 (Binary) | 10 (Decimal) = 1010 (Binary) | Pass |
| TC23 | Search not found | 1, 10, 5, 99 | No conversion found for 99 | No conversion found for 99 | Pass |
| TC24 | Invalid search | 1, 10, 5, xy | Invalid input: Enter digits 0-9 only. | Invalid input: Enter digits 0-9 only. | Pass |
| TC25 | Undo last | 1, 10, 3, 255, 6 | Deleted: 255 (Decimal) = FF (Hexadecimal) | Deleted: 255 (Decimal) = FF (Hexadecimal) | Pass |

**Total: 25, Passed: 25, Failed: 0**
