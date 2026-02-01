import tkinter as tk
import random
import os

class LudoGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Ludo Game - 4 Players Mini Project")

        self.current_player = 0
        self.players = ["Player 1", "Player 2", "Player 3", "Player 4"]
        self.colors = ["red", "blue", "green", "orange"]
        self.positions = [0, 0, 0, 0]

        self.turn_label = tk.Label(
            root,
            text=f"Turn: {self.players[self.current_player]}",
            font=("Arial", 20),
            fg=self.colors[self.current_player]
        )
        self.turn_label.pack(pady=10)

        
        self.dice_label = tk.Label(root)
        self.dice_label.pack(pady=10)

        base = os.path.dirname(__file__)

        
        self.dice_img = tk.PhotoImage(
            file=os.path.join(base, "icons", "dice.png")
        )

        
        self.trophy_img = tk.PhotoImage(
            file=os.path.join(base, "icons", "trophy.png")
        )


        self.dice_label.config(image=self.dice_img)
        self.dice_label.image = self.dice_img

        self.roll_button = tk.Button(
            root,
            text="Roll Dice",
            command=self.roll_dice,
            font=("Arial", 20)
        )
        self.roll_button.pack(pady=10)

        self.position_labels = []
        for i in range(4):
            lbl = tk.Label(
                root,
                text=f"{self.players[i]} Position: {self.positions[i]}",
                font=("Arial", 16),
                fg=self.colors[i]
            )
            lbl.pack()
            self.position_labels.append(lbl)

    def roll_dice(self):
        dice = random.randint(1, 6)

        
        self.dice_label.config(image=self.dice_img)
        self.dice_label.image = self.dice_img

        self.positions[self.current_player] += dice

        if self.positions[self.current_player] >= 50:
            self.positions[self.current_player] = 50


            self.dice_label.config(image=self.trophy_img)
            self.dice_label.image = self.trophy_img

            self.turn_label.config(
                text=f"{self.players[self.current_player]} Wins!",
                fg=self.colors[self.current_player]
            )

            self.roll_button.config(state="disabled")
            return

        self.position_labels[self.current_player].config(
            text=f"{self.players[self.current_player]} Position: {self.positions[self.current_player]}"
        )

        
        if dice != 6:
            self.current_player = (self.current_player + 1) % 4

        self.turn_label.config(
            text=f"Turn: {self.players[self.current_player]}",
            fg=self.colors[self.current_player]
        )

if __name__ == "__main__":
    root = tk.Tk()
    game = LudoGame(root)
    root.mainloop()
