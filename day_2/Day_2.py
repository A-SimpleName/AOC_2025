import re
import os
import sys

def main():
    with open("./input.txt") as f:
        invalid_sum = 0
        ranges = f.read().split(',')
        for r in ranges:
            limits = r.split('-')
            lower = int(limits[0])
            upper = int(limits[1])


            for number in range(lower, upper):
                res = bool(re.fullmatch(r"(.+)\1+", str(number)))
                if res:
                    invalid_sum += number




    print(invalid_sum)


    return 0
if __name__ == '__main__':
    status_code = main()
    sys.exit(status_code)