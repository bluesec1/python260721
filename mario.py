import tkinter as tk
import random

WIDTH = 800
HEIGHT = 500
GROUND_Y = 430
FPS = 60
GRAVITY = 0.55
MOVE_SPEED = 4.5
JUMP_POWER = 12


class MarioGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mario-like Game")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#6ec5ff", highlightthickness=0)
        self.canvas.pack()

        self.score = 0
        self.game_over = False
        self.win = False
        self.keys = {"Left": False, "Right": False, "Up": False}

        self.player = {"x": 80, "y": GROUND_Y - 40, "w": 32, "h": 40, "vx": 0, "vy": 0, "on_ground": True}
        self.platforms = [
            (0, GROUND_Y, WIDTH, 30),
            (180, 360, 140, 20),
            (420, 310, 140, 20),
            (620, 360, 140, 20),
        ]
        self.coins = [(240, 330), (470, 280), (680, 330)]
        self.enemies = [(300, GROUND_Y - 24), (560, GROUND_Y - 24)]

        self.canvas.bind_all("<KeyPress-Left>", self.on_key_down)
        self.canvas.bind_all("<KeyPress-Right>", self.on_key_down)
        self.canvas.bind_all("<KeyPress-Up>", self.on_key_down)
        self.canvas.bind_all("<KeyRelease-Left>", self.on_key_up)
        self.canvas.bind_all("<KeyRelease-Right>", self.on_key_up)
        self.canvas.bind_all("<KeyRelease-Up>", self.on_key_up)
        self.canvas.focus_set()

        self.draw_start_message()
        self.root.after(1000 // FPS, self.update)

    def on_key_down(self, event):
        if event.keysym in self.keys:
            self.keys[event.keysym] = True
            if event.keysym == "Up" and self.player["on_ground"]:
                self.player["vy"] = -JUMP_POWER
                self.player["on_ground"] = False

    def on_key_up(self, event):
        if event.keysym in self.keys:
            self.keys[event.keysym] = False

    def update(self):
        if not self.game_over and not self.win:
            if self.keys["Left"]:
                self.player["vx"] = -MOVE_SPEED
            elif self.keys["Right"]:
                self.player["vx"] = MOVE_SPEED
            else:
                self.player["vx"] = 0

            self.player["vy"] += GRAVITY
            self.player["x"] += self.player["vx"]
            self.player["y"] += self.player["vy"]

            if self.player["x"] < 0:
                self.player["x"] = 0
            if self.player["x"] + self.player["w"] > WIDTH:
                self.player["x"] = WIDTH - self.player["w"]

            self.player["on_ground"] = False
            if self.player["y"] + self.player["h"] >= GROUND_Y:
                self.player["y"] = GROUND_Y - self.player["h"]
                self.player["vy"] = 0
                self.player["on_ground"] = True
            else:
                for px, py, pw, ph in self.platforms:
                    if (
                        self.player["x"] + self.player["w"] > px
                        and self.player["x"] < px + pw
                        and self.player["y"] + self.player["h"] <= py + 8
                        and self.player["y"] + self.player["h"] + self.player["vy"] >= py
                        and self.player["vy"] >= 0
                    ):
                        self.player["y"] = py - self.player["h"]
                        self.player["vy"] = 0
                        self.player["on_ground"] = True
                        break

            for coin in list(self.coins):
                if self.rect_intersect(self.player, (coin[0], coin[1], 18, 18)):
                    self.coins.remove(coin)
                    self.score += 1

            for enemy in self.enemies:
                if self.rect_intersect(self.player, (enemy[0], enemy[1], 24, 24)):
                    self.game_over = True

            if self.score >= 3:
                self.win = True

            self.draw()

        self.root.after(1000 // FPS, self.update)

    def rect_intersect(self, a, b):
        return (
            a["x"] < b[0] + b[2]
            and a["x"] + a["w"] > b[0]
            and a["y"] < b[1] + b[3]
            and a["y"] + a["h"] > b[1]
        )

    def draw_start_message(self):
        self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 - 20,
            text="Mario-like Game\nArrow keys to move and jump\nCollect 3 coins!",
            fill="white",
            font=("Arial", 18, "bold"),
            justify="center",
        )

    def draw(self):
        self.canvas.delete("all")

        self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#6ec5ff", outline="")
        self.canvas.create_rectangle(0, GROUND_Y, WIDTH, HEIGHT, fill="#5cb85c", outline="")

        for px, py, pw, ph in self.platforms:
            self.canvas.create_rectangle(px, py, px + pw, py + ph, fill="#8d6e63", outline="#5d4037")

        for coin_x, coin_y in self.coins:
            self.canvas.create_oval(coin_x, coin_y, coin_x + 18, coin_y + 18, fill="#ffd54f", outline="#ffb300")

        for ex, ey in self.enemies:
            self.canvas.create_rectangle(ex, ey, ex + 24, ey + 24, fill="#7b4b3a", outline="#4e342e")

        self.draw_player()
        self.canvas.create_text(20, 20, text=f"Score: {self.score}", anchor="nw", fill="white", font=("Arial", 16, "bold"))

        if self.game_over:
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2, text="Game Over", fill="red", font=("Arial", 28, "bold"))
        elif self.win:
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2, text="You Win!", fill="#ffeb3b", font=("Arial", 28, "bold"))

    def draw_player(self):
        x = self.player["x"]
        y = self.player["y"]
        w = self.player["w"]
        h = self.player["h"]

        self.canvas.create_rectangle(x + 8, y + 8, x + w - 8, y + h - 8, fill="#f5c27b", outline="#d9a96e")
        self.canvas.create_rectangle(x + 8, y + 4, x + w - 8, y + 16, fill="#e53935", outline="#b71c1c")
        self.canvas.create_rectangle(x + 8, y + 18, x + w - 8, y + h - 8, fill="#1e88e5", outline="#1565c0")
        self.canvas.create_oval(x + 10, y + 4, x + 18, y + 12, fill="#f5c27b", outline="")
        self.canvas.create_oval(x + 18, y + 4, x + 26, y + 12, fill="#f5c27b", outline="")


def main():
    root = tk.Tk()
    MarioGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
