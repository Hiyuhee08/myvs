def is_sudoku_complete(board):
    # 빈 칸(0) 있는지 확인
    for row in board:
        if 0 in row:
            return False

    # 모든 칸 규칙 검사
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            board[i][j] = 0  # 잠시 비워서 자기 자신 제외
            if not is_valid(board, i, j, num):
                board[i][j] = num
                return False
            board[i][j] = num

    return True



# 수도쿠 보드 (0은 빈 칸)
board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

life = int(input('목숨 개수 정해줘영:'))


# 보드 출력 함수
def print_board(b):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(b[i][j] if b[i][j] != 0 else ".", end=" ")
        print()

# 숫자 넣을 수 있는지 확인
def is_valid(b, row, col, num):
    # 가로 체크
    if num in b[row]:
        return False

    # 세로 체크
    for i in range(9):
        if b[i][col] == num:
            return False

    # 3x3 박스 체크
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if b[i][j] == num:
                return False

    return True

# 게임 루프
while True:
    print_board(board)
    if life == 0:
            print('GAME OVER!!!!! ㅋ')
            break

    row = int(input("행 입력 (0~8, 종료는 -1): "))
    if row == -1:
        if is_sudoku_complete(board):
            print("🎉 수도쿠 완성! 정답입니다!")
        break
    col = int(input("열 입력 (0~8): "))
    num = int(input("넣을 숫자 (1~9): "))

    if board[row][col] != 0:
        print("❌ 이미 숫자가 있어요!")
        continue

    if is_valid(board, row, col, num):
        board[row][col] = num
        print("✅ 입력 완료!")
    else:
        life = life -1
        print("❌ 규칙에 맞지 않는 숫자입니다.")
        
           
