# Parallel MCTS Connect Four

A Connect Four game implemented in Python featuring an AI opponent powered by **Monte Carlo Tree Search (MCTS)** and an optimized **Parallel MCTS** implementation using multiprocessing. The project also includes a graphical user interface (GUI) with multiple game modes and performance analysis comparing sequential and parallel execution.

## Features

- Classic Connect Four game engine
- Monte Carlo Tree Search (MCTS) AI
- Parallel MCTS using Python multiprocessing
- Human vs Human mode
- Human vs AI mode
- AI vs AI mode
- Adjustable AI difficulty levels
- Interactive GUI built with Tkinter
- Performance benchmarking with speedup and efficiency analysis

## Technologies Used

- Python
- Tkinter
- Multiprocessing
- Monte Carlo Tree Search (MCTS)

## Project Structure

```
Parallel-MCTS-Connect-Four/
│
├── connect_four.py          # Game engine and board logic
├── mcts.py                  # Sequential MCTS implementation
├── parallel_mcts.py         # Parallel MCTS implementation
├── gui.py                   # Graphical user interface
├── performance_test.py      # Performance benchmarking
├── main.py                  # Console version
└── MCTS documentation.pdf   # Project documentation
```

## How It Works

The AI uses the Monte Carlo Tree Search algorithm to evaluate possible moves by performing repeated game simulations. The parallel implementation distributes these simulations across multiple worker processes, reducing execution time while maintaining decision quality.

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Parallel-MCTS-Connect-Four.git
cd Parallel-MCTS-Connect-Four
```

No external libraries are required. The project uses only Python's standard library.

## Running the Project

### Graphical Interface

```bash
python gui.py
```

### Console Version

```bash
python main.py
```

### Performance Evaluation

```bash
python performance_test.py
```

## AI Difficulty Levels

| Difficulty | Simulations |
|------------|------------:|
| Easy | 500 |
| Medium | 2,000 |
| Hard | 6,000 |

## Performance Results

The parallel implementation significantly improves execution time compared to the sequential version.

| Workers | Execution Time | Speedup |
|---------:|---------------:|--------:|
| 1 (Sequential) | 5.10 s | 1.00× |
| 2 | 2.83 s | 1.80× |
| 4 | 1.81 s | 2.81× |
| 8 | 1.68 s | 3.04× |

## Learning Objectives

This project demonstrates:

- Artificial Intelligence in game development
- Monte Carlo Tree Search (MCTS)
- Parallel programming with multiprocessing
- Game engine development
- Performance optimization
- GUI application development

## Authors

- Noel Zani
- Nikol Dalipi
- Alesia Dardha
- Suada Terolli

## License

This project was developed for academic purposes.
