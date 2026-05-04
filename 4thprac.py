def print_solution(board, n):
    for i in range(n):
        for j in range(n):
            print("Q" if board[i][j] == 1 else ".", end=" ")
        print()
    print()


def solve_nqueens(n):
    board = [[0 for _ in range(n)] for _ in range(n)]

    left_row = [0] * n
    upper_diag = [0] * (2 * n - 1)
    lower_diag = [0] * (2 * n - 1)

    def solve(col):
        if col == n:
            print_solution(board, n)
            return True

        for row in range(n):
            if (left_row[row] == 0 and
                lower_diag[row + col] == 0 and
                upper_diag[n - 1 + col - row] == 0):

                board[row][col] = 1
                left_row[row] = 1
                lower_diag[row + col] = 1
                upper_diag[n - 1 + col - row] = 1

                if solve(col + 1):
                    return True

                board[row][col] = 0
                left_row[row] = 0
                lower_diag[row + col] = 0
                upper_diag[n - 1 + col - row] = 0

        return False

    if not solve(0):
        print("No solution exists")


n = int(input("Enter value of N: "))


solve_nqueens(n)