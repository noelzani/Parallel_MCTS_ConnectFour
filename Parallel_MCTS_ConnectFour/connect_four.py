#This component contains the main game logic. It manages the board 
# representation, player turns, available moves, and win detection. 
# It ensures that every move follows the rules of Connect Four.
import copy

ROWS = 6
COLS = 7
EMPTY = 0
PLAYER1 = 1
PLAYER2 = 2


class ConnectFour:
    def __init__(self):
        self.board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
        self.current_player = PLAYER1

    def copy(self):
        new_game = ConnectFour()
        new_game.board = copy.deepcopy(self.board)
        new_game.current_player = self.current_player
        return new_game

    def get_valid_moves(self):
        return [col for col in range(COLS) if self.board[0][col] == EMPTY]

    def make_move(self, col):
        if col not in self.get_valid_moves():
            return False

        for row in range(ROWS - 1, -1, -1):
            if self.board[row][col] == EMPTY:
                self.board[row][col] = self.current_player
                break

        self.current_player = PLAYER2 if self.current_player == PLAYER1 else PLAYER1
        return True

    def is_full(self):
        return len(self.get_valid_moves()) == 0

    def check_winner(self):
        for row in range(ROWS):
            for col in range(COLS):
                player = self.board[row][col]
                if player == EMPTY:
                    continue

                if col + 3 < COLS and all(self.board[row][col + i] == player for i in range(4)):
                    return player

                if row + 3 < ROWS and all(self.board[row + i][col] == player for i in range(4)):
                    return player

                if row + 3 < ROWS and col + 3 < COLS and all(self.board[row + i][col + i] == player for i in range(4)):
                    return player

                if row + 3 < ROWS and col - 3 >= 0 and all(self.board[row + i][col - i] == player for i in range(4)):
                    return player

        return None

    def is_terminal(self):
        return self.check_winner() is not None or self.is_full()

    def print_board(self):
        for row in self.board:
            print(row)
        print("0  1  2  3  4  5  6")
