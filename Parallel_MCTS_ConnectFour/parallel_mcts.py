#This component implements the parallel version of MCTS.
#  The simulation workload is divided among multiple workers,
#  allowing several simulations to run at the same time. 
# After all workers complete their tasks, the results are 
# combined and the best move is selected.
import math
import random
import multiprocessing
from connect_four import ConnectFour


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
            key=lambda child: (child.wins / child.visits)
            + c * math.sqrt(math.log(self.visits) / child.visits)
        )


def simulate_random_game(game):
    game = game.copy()

    while not game.is_terminal():
        move = random.choice(game.get_valid_moves())
        game.make_move(move)

    return game.check_winner()


def run_mcts_worker(args):
    game, simulations = args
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

    results = {}

    for child in root.children:
        results[child.move] = child.visits

    return results


def parallel_mcts_search(game, simulations=1000, workers=4):
    simulations_per_worker = simulations // workers

    tasks = [(game.copy(), simulations_per_worker) for _ in range(workers)]

    with multiprocessing.Pool(processes=workers) as pool:
        worker_results = pool.map(run_mcts_worker, tasks)

    combined_results = {}

    for result in worker_results:
        for move, visits in result.items():
            if move not in combined_results:
                combined_results[move] = 0
            combined_results[move] += visits

    best_move = max(combined_results, key=combined_results.get)
    return best_move
