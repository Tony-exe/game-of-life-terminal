import random
import time
import os

#
# Function that initialize the board ad empty
# Return -> a board filled with all 0
#
def dead_state(width, height):
    return [[0 for _ in range(width)] for _ in range (height)]

#
# Function that initialize the board with random values between 1 and 0
# Return -> state: the random state of the board
#
def random_state(width, height):
    state = dead_state(width, height)
    for h in range(height):
        for w in range(width):
            random_number = random.uniform(0,1)
            if random_number >= 0.5:
                random_number = 1
            else:
                random_number = 0
            state[h][w] = random_number
    return state

#
# Function that checks how many alive cells are around a cell in (x,y) position
# Return -> number of alive cells
#
def check_around(board, y, x):
    alive = 0
    h, w = len(board), len(board[0])
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0:
                continue  # salta la cella stessa
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:   # protegge i bordi
                if board[ny][nx] == 1:
                    alive += 1
    return alive

#
# Function that calculate the next state following the rules
# Return -> new_board_state: the new state of the board
#
def next_board_state(board_state):
    h, w = len(board_state), len(board_state[0])
    new_board_state = dead_state(w, h)
    for row in range(h):
        for col in range(w):
            element = board_state[row][col]
            alives = check_around(board_state, row, col)
            if element == 1:
                if(alives in (2,3)):
                    new_board_state[row][col] = 1
                elif(alives == 0 or alives == 1 or alives > 3):
                    new_board_state[row][col] = 0
            else:
                if(alives == 3):
                    new_board_state[row][col] = 1
                else:
                    new_board_state[row][col] = 0
    return new_board_state


#
# Function that renders the state of the board by printing the board using ACII characters
# █ for 1 and " " for 0
#
def render(state):
    for r in range(len(state)):
        row = "| "
        for c in state[r]:
            if(c == 1):
                row += "█"
            else:
                row += " "
        row += " |"
        print(row)

def main():
    board = random_state(170, 54)
    for _ in range(1000):
        board = next_board_state(board)
        os.system("cls")
        render(board)
        time.sleep(1/30)

if __name__ == "__main__":
    main()