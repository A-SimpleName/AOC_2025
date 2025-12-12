import re
import os
import sys
from operator import indexOf


def main():
    with open("./input.txt") as f:
        banks = f.readlines()
        joltage_string = ''
        joltage = 0

        for bank in banks:
            digits = list(bank.strip())
            k = 12
            end = len(digits)-k
            window = digits[:end+1]
            next_digit = max(window)
            pos = window.index(next_digit)

            joltage_string = next_digit
            digits = digits[pos+1:]
            for remaining in range(11, 0, -1):
                end = len(digits) - remaining
                window = digits[:end + 1]
                next_digit = max(window)
                pos = window.index(next_digit)

                joltage_string += next_digit
                digits = digits[pos + 1:]

            joltage += int(joltage_string)

    print(joltage)

    return 0
if __name__ == '__main__':
    status_code = main()
    sys.exit(status_code)