
import tkinter as tk
import random

root = tk.Tk()
root.title("LCA")
root.geometry("400x400")

player_choice = tk.StringVar(value="")

result_label = tk.Label(root, text="", font=("Arial", 30))
result_label.pack(expand=True)

bot_label = tk.Label(root, text="", font=("Arial", 20))
bot_label.pack()

def start_round():
    choice = player_choice.get()
    if choice == "":
        return

    enemy = random.choice(["rock", "scissor", "paper"])

    if choice == enemy:
        result = "="
    elif (choice == "rock" and enemy == "scissor") or \
         (choice == "scissor" and enemy == "paper") or \
         (choice == "paper" and enemy == "rock"):
        result = "W"
    else:
        result = "L"

    result_label.config(text=result)
    bot_label.config(text=enemy)

frame = tk.Frame(root)
frame.pack(pady=20)

btn1 = tk.Button(frame, text="rock", font=("Arial", 20), width=8, command=lambda: player_choice.set("rock"))
btn2 = tk.Button(frame, text="scissor", font=("Arial", 20), width=8, command=lambda: player_choice.set("scissor"))
btn3 = tk.Button(frame, text="paper", font=("Arial", 20), width=8, command=lambda: player_choice.set("paper"))

btn1.grid(row=0, column=0, padx=5)
btn2.grid(row=0, column=1, padx=5)
btn3.grid(row=0, column=2, padx=5)

start_btn = tk.Button(root, text="START", font=("Arial", 15), command=start_round)
start_btn.pack(pady=10)

root.mainloop()