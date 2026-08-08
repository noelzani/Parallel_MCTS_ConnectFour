#This file contains the sequential implementation of the 
# Monte Carlo Tree Search algorithm. It performs the four
#  MCTS phases: selection, expansion, simulation, and backpropagation
#  using a single execution process.
import math
import random
from connect_four import ConnectFour, PLAYER1, PLAYER2


class MCTSNode:
    def __init__(self, game, parent=None, move=None):
        self.game = game
        self.parent = parent
        self.move = move
        self.children = []
        self.visits = 0
        self.wins = 0
        self.untried_moves = game.get_valid_moves()

    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def best_child(self, c=1.41):
        return max(
            self.children,
            key=lambda child: (child.wins / child.visits) +
            c * math.sqrt(math.log(self.visits) / child.visits)
        )


def simulate_random_game(game):
    game = game.copy()

    while not game.is_terminal():
        move = random.choice(game.get_valid_moves())
        game.make_move(move)

    return game.check_winner()


def mcts_search(game, simulations=1000):
    root = MCTSNode(game.copy())
    ai_player = game.current_player

    for _ in range(simulations):
        node = root

        while node.is_fully_expanded() and node.children:
            node = node.best_child()

        if not node.game.is_terminal() and node.untried_moves:
            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)

            new_game = node.game.copy()
            new_game.make_move(move)

            child = MCTSNode(new_game, parent=node, move=move)
            node.children.append(child)
            node = child

        winner = simulate_random_game(node.game)

        while node is not None:
            node.visits += 1

            if winner == ai_player:
                node.wins += 1
            elif winner is None:
                node.wins += 0.5

            node = node.parent

    best_move = max(root.children, key=lambda child: child.visits).move
    return best_move