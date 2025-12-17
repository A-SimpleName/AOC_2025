import sys
import os

# inclusive range
class Range:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __str__(self):
        return '%s-%s'%(self.start, self.end)

def main():
    total_fresh_ids = 0
    ranges_list = list()
    range_starts = list()
    range_ends = list()

    with open('./input.txt') as f:
        lines = f.read().strip()
        ranges, ids = lines.split('\n\n')

        ranges = [line.strip() for line in ranges.split('\n')]
        ids = ids.split('\n')
        ids = [int(line) for line in ids]

        for line in ranges:
            start, end = [int(number) for number in line.split('-')]
            range_starts.append(start)
            range_ends.append(end)

        range_starts.sort()
        range_ends.sort()

        for i in range(1, len(range_starts)):
            if range_ends[i - 1] >= range_starts[i]:
                range_ends[i - 1] = range_starts[i] - 1

        for i in range(0, len(range_starts)):
            total_fresh_ids += range_ends[i] - range_starts[i] + 1

        print(total_fresh_ids)

    return 0
if __name__ == '__main__':
    status_code = main()
    sys.exit(status_code)