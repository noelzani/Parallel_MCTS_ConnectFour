#The graphical user interface provides an interactive way 
# to use the application. It supports different game modes
# ] including Human vs Human, Human vs AI, and AI vs AI. 
# It also allows the user to select AI difficulty levels and restart the game.
import tkinter as tk
from tkinter import ttk
from connect_four import ConnectFour
from parallel_mcts import parallel_mcts_search

CELL_SIZE = 78
ROWS = 6
COLS = 7

DIFFICULTY = {
    "Easy": 500,
    "Medium": 2000,
    "Hard": 6000
}


class ConnectFourGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Parallel MCTS Connect Four")
        self.root.geometry("760x720")
        self.root.configure(bg="#0F172A")
        self.root.resizable(False, False)

        self.game = ConnectFour()
        self.game_started = False
        self.ai_thinking = False

        self.mode_var = tk.StringVar(value="Human vs AI")
        self.difficulty_var = tk.StringVar(value="Medium")

        self.build_ui()
        self.draw_board()

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="Parallel MCTS Connect Four",
            font=("Arial", 24, "bold"),
            bg="#0F172A",
            fg="#F8FAFC"
        )
        title.pack(pady=(18, 5))

        subtitle = tk.Label(
            self.root,
            text="AI Game Engine using Parallel Monte Carlo Tree Search",
            font=("Arial", 12),
            bg="#0F172A",
            fg="#CBD5E1"
        )
        subtitle.pack(pady=(0, 15))

        control_frame = tk.Frame(self.root, bg="#1E293B", padx=18, pady=14)
        control_frame.pack(pady=5)

        tk.Label(
            control_frame,
            text="Game Mode:",
            font=("Arial", 11, "bold"),
            bg="#1E293B",
            fg="#F8FAFC"
        ).grid(row=0, column=0, padx=8)

        mode_menu = ttk.Combobox(
            control_frame,
            textvariable=self.mode_var,
            values=["Human vs Human", "Human vs AI", "AI vs AI"],
            state="readonly",
            width=18
        )
        mode_menu.grid(row=0, column=1, padx=8)

        tk.Label(
            control_frame,
            text="Difficulty:",
            font=("Arial", 11, "bold"),
            bg="#1E293B",
            fg="#F8FAFC"
        ).grid(row=0, column=2, padx=8)

        difficulty_menu = ttk.Combobox(
            control_frame,
            textvariable=self.difficulty_var,
            values=["Easy", "Medium", "Hard"],
            state="readonly",
            width=12
        )
        difficulty_menu.grid(row=0, column=3, padx=8)

        self.start_button = tk.Button(
            control_frame,
            text="Start Game",
            font=("Arial", 11, "bold"),
            bg="#22C55E",
            fg="white",
            activebackground="#16A34A",
            activeforeground="white",
            width=13,
            relief="flat",
            command=self.start_game
        )
        self.start_button.grid(row=0, column=4, padx=8)

        self.restart_button = tk.Button(
            control_frame,
            text="Restart",
            font=("Arial", 11, "bold"),
            bg="#EF4444",
            fg="white",
            activebackground="#DC2626",
            activeforeground="white",
            width=10,
            relief="flat",
            command=self.restart_game
        )
        self.restart_button.grid(row=0, column=5, padx=8)

        self.canvas = tk.Canvas(
            self.root,
            width=COLS * CELL_SIZE,
            height=ROWS * CELL_SIZE,
            bg="#2563EB",
            highlightthickness=0
        )
        self.canvas.pack(pady=20)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.status_label = tk.Label(
            self.root,
            text="Choose a mode and press Start Game.",
            font=("Arial", 15, "bold"),
            bg="#0F172A",
            fg="#F8FAFC"
        )
        self.status_label.pack(pady=5)

        self.info_label = tk.Label(
            self.root,
            text="X = Player 1     O = Player 2",
            font=("Arial", 11),
            bg="#0F172A",
            fg="#94A3B8"
        )
        self.info_label.pack()

    def draw_board(self):
        self.canvas.delete("all")

        for row in range(ROWS):
            for col in range(COLS):
                x1 = col * CELL_SIZE + 8
                y1 = row * CELL_SIZE + 8
                x2 = x1 + CELL_SIZE - 16
                y2 = y1 + CELL_SIZE - 16

                value = self.game.board[row][col]

                if value == 1:
                    color = "#EF4444"
                elif value == 2:
                    color = "#FACC15"
                else:
                    color = "#E0F2FE"

                self.canvas.create_oval(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="#0F172A",
                    width=3
                )

        for col in range(COLS):
            self.canvas.create_text(
                col * CELL_SIZE + CELL_SIZE // 2,
                ROWS * CELL_SIZE - 12,
                text=str(col),
                fill="#0F172A",
                font=("Arial", 10, "bold")
            )

    def start_game(self):
        self.game_started = True
        self.status_label.config(text=f"Game started: {self.mode_var.get()}")

        if self.mode_var.get() == "AI vs AI":
            self.root.after(500, self.ai_turn)

        elif self.mode_var.get() == "Human vs AI":
            self.status_label.config(text="Your turn. Click a column.")

        else:
            self.status_label.config(text="Player 1's turn. Click a column.")

    def restart_game(self):
        self.game = ConnectFour()
        self.game_started = False
        self.ai_thinking = False
        self.draw_board()
        self.status_label.config(text="Game restarted. Choose a mode and press Start Game.")
        self.start_button.config(state="normal")

    def handle_click(self, event):
        if not self.game_started or self.ai_thinking or self.game.is_terminal():
            return

        col = event.x // CELL_SIZE

        if col < 0 or col >= COLS:
            return

        mode = self.mode_var.get()

        if mode == "AI vs AI":
            return

        if mode == "Human vs AI" and self.game.current_player != 1:
            return

        if not self.game.make_move(col):
            self.status_label.config(text="Invalid move. Choose another column.")
            return

        self.draw_board()

        if self.check_game_over():
            return

        if mode == "Human vs Human":
            self.status_label.config(text=f"Player {self.game.current_player}'s turn.")
        elif mode == "Human vs AI":
            self.status_label.config(text="AI is thinking...")
            self.root.after(400, self.ai_turn)

    def ai_turn(self):
        if not self.game_started or self.game.is_terminal():
            return

        self.ai_thinking = True
        self.status_label.config(text=f"Player {self.game.current_player} AI is thinking...")
        self.root.update()

        simulations = DIFFICULTY[self.difficulty_var.get()]

        move = parallel_mcts_search(
            self.game,
            simulations=simulations,
            workers=4
        )

        self.game.make_move(move)
        self.ai_thinking = False
        self.draw_board()

        if self.check_game_over():
            return

        mode = self.mode_var.get()

        if mode == "AI vs AI":
            self.status_label.config(text=f"AI played column {move}. Next AI turn...")
            self.root.after(700, self.ai_turn)

        elif mode == "Human vs AI":
            self.status_label.config(text=f"AI played column {move}. Your turn.")

    def check_game_over(self):
        winner = self.game.check_winner()

        if winner:
            self.status_label.config(text=f"Player {winner} wins!")
            self.game_started = False
            return True

        if self.game.is_full():
            self.status_label.config(text="The game ended in a draw.")
            self.game_started = False
            return True

        return False


if __name__ == "__main__":
    root = tk.Tk()
    app = ConnectFourGUI(root)
    root.mainloop()
