from collections import Counter
from pathlib import Path
import heapq

if __name__ == '__main__':
    from sys import argv, exit

    argc = len(argv)

    if argc != 2:
        print(f'usage: {argv[0]} input.txt')
        exit()

    filename = Path(argv[1])

    counter: Counter[int] = Counter()

    try:
        with open(filename) as file:
            for line in file:
                num = int(line.strip())
                counter[num] += 1

    except FileNotFoundError:
        print('File does not exists.')
        exit()

    least_common = heapq.nsmallest(3, counter.items(), key=lambda x : x[1])

    print('The three least common IDs are', least_common)
    print('Multiplying together gives', least_common[0][0]*least_common[1][0]*least_common[2][0])
