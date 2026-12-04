from collections import Counter
from pathlib import Path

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

    common_num = counter.most_common(3)

    print('The three most common IDs are', common_num)
    print('Multiplying together gives', common_num[0][0]*common_num[1][0]*common_num[2][0])
