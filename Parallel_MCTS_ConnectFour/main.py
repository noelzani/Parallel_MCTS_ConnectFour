from connect_four import ConnectFour
from parallel_mcts import parallel_mcts_search


def print_pretty_board(board):

    symbols = {
        0: ".",
        1: "X",
        2: "O"
    }

    print()

    for row in board:
        print(" ".join(symbols[cell] for cell in row))

    print("0 1 2 3 4 5 6")
    print()


if __name__ == "__main__":

    game = ConnectFour()

    while not game.is_terminal():

        print_pretty_board(game.board)

        move = parallel_mcts_search(
            game,
            simulations=2000,
            workers=4
        )

        print(
            f"Player {game.current_player} "
            f"plays column {move}"
        )

        game.make_move(move)

    print_pretty_board(game.board)

    winner = game.check_winner()

    if winner:
        print(f"Winner: Player {winner}")
    else:
        print("Draw")
