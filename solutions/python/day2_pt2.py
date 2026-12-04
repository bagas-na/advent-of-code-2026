import sys

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'usage: {sys.argv[0]} input_file')
        sys.exit()

    instruction = ''
    with open(sys.argv[1]) as file:
        instruction = file.read().strip()

    # roygbv
    # r = next 6k
    # o = next 6k+1
    # y = next 6k+2
    # g = next 6k+3
    # b = next 6k+4
    # v = next 6k+5
    modulus = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    print(f'instruction', instruction, 'becomes')
    instruction = sorted(instruction, key=lambda x: -modulus[x])
    print(instruction)

    pos = 0
    for i in instruction:
        jump = (modulus[i] - pos) % 6
        if jump == 0: jump = 6
        pos += jump

    print('Total distance:', pos)
