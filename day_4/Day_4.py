import os
import sys

class Point:
    def __init__(self, row, col):
        self.row = row
        self.col = col

    def __str__(self):
        return "{%s / %s}"%(self.row, self.col)

def main():
    with open("./input.txt") as f:
        lines = f.readlines()
        lines = [line.strip('\n') for line in lines]
        lines = [list(line) for line in lines]

        accessible_rolls = 0

        while True:
            removable_roll_indices = list()


            for line_idx in range(len(lines)):
                for roll_idx in range(len(lines[line_idx])):
                    if lines[line_idx][roll_idx] == '@':
                        adjacent = 0
                        start_idx_relative_x = -1
                        end_idx_relative_x = 1
                        start_idx_relative_y = -1
                        end_idx_relative_y = 1
                        if line_idx == 0:
                            start_idx_relative_y = 0
                        if line_idx == len(lines[line_idx]) - 1:
                            end_idx_relative_y = 0
                        if roll_idx == 0:
                            start_idx_relative_x = 0
                        if roll_idx == len(lines[line_idx]) - 1:
                            end_idx_relative_x = 0

                        for adjacent_line_idx in range(start_idx_relative_y, end_idx_relative_y + 1):
                            for adjacent_col_idx in range(start_idx_relative_x, end_idx_relative_x + 1):
                                if lines[line_idx + adjacent_line_idx][roll_idx + adjacent_col_idx] == '@':
                                    adjacent += 1

                        adjacent -= 1

                        if adjacent < 4:
                            accessible_rolls += 1
                            removable_roll_indices.append(Point(line_idx, roll_idx))

            for spot in removable_roll_indices:
                lines[spot.row][spot.col] = '.'

            if len(removable_roll_indices) > 0:
                continue
            else:
                break

        print(accessible_rolls)
        print(len(lines)*len(lines[0]))



    return 0
if __name__ == '__main__':
    status_code = main()