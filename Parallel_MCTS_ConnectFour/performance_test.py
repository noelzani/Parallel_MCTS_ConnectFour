#This file is responsible for testing and evaluating 
# the performance of the system. It compares the execution
#  time of sequential and parallel MCTS implementations using
#  different numbers of workers.
import time

from connect_four import ConnectFour
from mcts import mcts_search
from parallel_mcts import parallel_mcts_search


def test_serial(simulations):
    game = ConnectFour()

    start = time.time()

    mcts_search(game, simulations)

    end = time.time()

    return end - start


def test_parallel(simulations, workers):
    game = ConnectFour()

    start = time.time()

    parallel_mcts_search(game, simulations, workers)

    end = time.time()

    return end - start


if __name__ == "__main__":

    simulations = 10000

    print("\n=== SERIAL ===")
    serial_time = test_serial(simulations)
    print(f"1 Worker: {serial_time:.4f} sec")

    print("\n=== PARALLEL ===")

    for workers in [2, 4, 8]:

        parallel_time = test_parallel(simulations, workers)

        speedup = serial_time / parallel_time
        efficiency = speedup / workers

        print(
            f"{workers} Workers | "
            f"Time: {parallel_time:.4f}s | "
            f"Speedup: {speedup:.2f} | "
            f"Efficiency: {efficiency:.2f}"
        )
