import random
import tkinter as tk

WIDTH = 10
HEIGHT = 20
CELL_SIZE = 28
BOARD_WIDTH = WIDTH * CELL_SIZE
BOARD_HEIGHT = HEIGHT * CELL_SIZE
DROP_MS = 500

SHAPES = {
    "I": [(0, 0), (1, 0), (2, 0), (3, 0)],
    "O": [(0, 0), (1, 0), (0, 1), (1, 1)],
    "T": [(1, 0), (0, 1), (1, 1), (2, 1)],
    "S": [(1, 0), (2, 0), (0, 1), (1, 1)],
    "Z": [(0, 0), (1, 0), (1, 1), (2, 1)],
    "J": [(0, 0), (0, 1), (1, 1), (2, 1)],
    "L": [(2, 0), (0, 1), (1, 1), (2, 1)],
}

COLORS = {
    "I": "#00e5ff",
    "O": "#ffd54f",
    "T": "#ab47bc",
    "S": "#66bb6a",
    "Z": "#ef5350",
    "J": "#5c6bc0",
    "L": "#ff8a65",
}


class Piece:
    def __init__(self, shape, x, y):
        self.shape = shape
        self.cells = list(SHAPES[shape])
        self.x = x
        self.y = y

    def get_cells(self):
        return [(x + self.x, y + self.y) for x, y in self.cells]


class TetrisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Tetris")
        self.root.resizable(False, False)

        self.board = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
        self.score = 0
        self.game_over = False
        self.current_piece = None
        self.next_piece = None

        self.canvas = tk.Canvas(root, width=BOARD_WIDTH + 180, height=BOARD_HEIGHT, bg="#111111", highlightthickness=0)
        self.canvas.pack()

        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 16, "bold"), bg="#111111", fg="white")
        self.score_label.pack(side=tk.BOTTOM, pady=5)

        self.canvas.bind_all("<Left>", lambda event: self.move_piece(-1, 0))
        self.canvas.bind_all("<Right>", lambda event: self.move_piece(1, 0))
        self.canvas.bind_all("<Down>", lambda event: self.soft_drop())
        self.canvas.bind_all("<Up>", lambda event: self.rotate_piece())
        self.canvas.bind_all("<space>", lambda event: self.hard_drop())

        self.start_game()

    def start_game(self):
        self.board = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
        self.score = 0
        self.game_over = False
        self.current_piece = self.spawn_piece()
        self.next_piece = self.spawn_piece()
        self.update_score()
        self.draw()
        self.root.after(DROP_MS, self.tick)

    def spawn_piece(self):
        shape = random.choice(list(SHAPES.keys()))
        x = WIDTH // 2 - 1
        y = 0
        piece = Piece(shape, x, y)
        return piece

    def tick(self):
        if self.game_over:
            return
        if not self.move_piece(0, 1):
            self.lock_piece()
            self.current_piece = self.next_piece
            self.next_piece = self.spawn_piece()
            if not self.can_place(self.current_piece.get_cells()):
                self.game_over = True
                self.draw()
                return
        self.draw()
        self.root.after(DROP_MS, self.tick)

    def can_place(self, cells, x_offset=0, y_offset=0):
        for x, y in cells:
            nx = x + x_offset
            ny = y + y_offset
            if nx < 0 or nx >= WIDTH or ny >= HEIGHT:
                return False
            if ny >= 0 and self.board[ny][nx] != 0:
                return False
        return True

    def move_piece(self, dx, dy):
        if self.game_over or self.current_piece is None:
            return False
        new_x = self.current_piece.x + dx
        new_y = self.current_piece.y + dy
        if self.can_place(self.current_piece.get_cells(), dx, dy):
            self.current_piece.x = new_x
            self.current_piece.y = new_y
            self.draw()
            return True
        return False

    def soft_drop(self):
        if self.move_piece(0, 1):
            self.score += 1
            self.update_score()

    def hard_drop(self):
        while self.move_piece(0, 1):
            pass
        self.lock_piece()
        self.current_piece = self.next_piece
        self.next_piece = self.spawn_piece()
        if not self.can_place(self.current_piece.get_cells()):
            self.game_over = True
        self.draw()

    def rotate_piece(self):
        if self.game_over or self.current_piece is None:
            return
        rotated = [(-y, x) for x, y in self.current_piece.cells]
        for offset in [(0, 0), (-1, 0), (1, 0), (-2, 0), (2, 0), (0, -1), (0, 1)]:
            if self.can_place(rotated, self.current_piece.x + offset[0], self.current_piece.y + offset[1]):
                self.current_piece.cells = rotated
                self.current_piece.x += offset[0]
                self.current_piece.y += offset[1]
                self.draw()
                return

    def lock_piece(self):
        for x, y in self.current_piece.get_cells():
            if y >= 0:
                self.board[y][x] = self.current_piece.shape
        self.clear_lines()

    def clear_lines(self):
        new_board = []
        cleared = 0
        for row in self.board:
            if 0 not in row:
                cleared += 1
            else:
                new_board.append(row)
        while len(new_board) < HEIGHT:
            new_board.insert(0, [0 for _ in range(WIDTH)])
        self.board = new_board
        if cleared:
            self.score += cleared * 100
            self.update_score()

    def update_score(self):
        self.score_label.config(text=f"Score: {self.score}")

    def draw(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(0, 0, BOARD_WIDTH, BOARD_HEIGHT, fill="#111111", outline="#222222")

        for y in range(HEIGHT):
            for x in range(WIDTH):
                if self.board[y][x] != 0:
                    self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE, (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                                 fill=COLORS[self.board[y][x]], outline="#333333")

        if self.current_piece:
            for x, y in self.current_piece.get_cells():
                if 0 <= y < HEIGHT and 0 <= x < WIDTH:
                    self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE, (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                                 fill=COLORS[self.current_piece.shape], outline="#333333")

        self.canvas.create_text(BOARD_WIDTH + 40, 30, text="Next", fill="white", font=("Arial", 14, "bold"))
        if self.next_piece:
            for x, y in self.next_piece.cells:
                self.canvas.create_rectangle(BOARD_WIDTH + 20 + x * CELL_SIZE * 0.7, 60 + y * CELL_SIZE * 0.7,
                                             BOARD_WIDTH + 20 + (x + 1) * CELL_SIZE * 0.7,
                                             60 + (y + 1) * CELL_SIZE * 0.7,
                                             fill=COLORS[self.next_piece.shape], outline="#333333")

        if self.game_over:
            self.canvas.create_text(BOARD_WIDTH // 2, BOARD_HEIGHT // 2, text="GAME OVER", fill="white",
                                    font=("Arial", 24, "bold"))


def main():
    root = tk.Tk()
    TetrisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
