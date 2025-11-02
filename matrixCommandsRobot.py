def solution(matrix, commands):
    def swap_rows(a, r1, r2):
        a[r1], a[r2] = a[r2], a[r1]

    def swap_cols(a, c1, c2):
        for i in range(len(a)):
            a[i][c1], a[i][c2] = a[i][c2], a[i][c1]

    def reverse_row(a, r):
        a[r] = a[r][::-1]

    def reverse_col(a, c):
        i, j = 0, len(a) - 1
        while i < j:
            a[i][c], a[j][c] = a[j][c], a[i][c]
            i += 1
            j -= 1

    def rotate_90_clockwise(a):
        # Works for any MxN matrix (result is NxM)
        return [list(row) for row in zip(*a[::-1])]

    for cmd in commands:
        parts = cmd.split()
        op = parts[0]

        if op == "swapRows":
            r1 = int(parts[1]); r2 = int(parts[2])
            swap_rows(matrix, r1, r2)

        elif op == "swapColumns":
            c1 = int(parts[1]); c2 = int(parts[2])
            swap_cols(matrix, c1, c2)

        elif op == "reverseRow":
            r = int(parts[1])
            reverse_row(matrix, r)

        elif op == "reverseColumn":
            c = int(parts[1])
            reverse_col(matrix, c)

        elif op == "rotate90Clockwise":
            matrix = rotate_90_clockwise(matrix)

        else:
            # Python-2/3 safe error message (no f-strings)
            raise ValueError("Unknown command: " + cmd)

    return matrix
