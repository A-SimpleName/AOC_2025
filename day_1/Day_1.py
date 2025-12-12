import sys
import os


def main():
    dial = 50
    zero_point_counter = 0
    with open("./input.txt") as f:
        for line in f:
            if line[0] == 'R':
                dial += int(line[1:])

                zero_point_counter += int(dial / 100)
                dial = dial % 100
            else:
                wasZero = dial == 0
                dial -= int(line[1:])

                if dial <= 0 and not wasZero:
                    zero_point_counter += 1

                zero_point_counter += abs(int(dial / 100))

                dial = (100 + dial % 100) % 100

    print(zero_point_counter)

    return 0
if __name__ == '__main__':
    status_code = main()
    if status_code != 1:
        sys.exit(status_code)
