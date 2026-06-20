# ==========================================================
# NUMBER GUESSING GAME
# Software Development Internship - Task 2
# Developed using Python, Tkinter and Random Module
# ==========================================================

# Import GUI library
from tkinter import *

# Import popup message boxes
from tkinter import messagebox

# Import random module
import random

# ==========================================================
# GAME VARIABLES
# ==========================================================

# Generate random number between 1 and 100
secret_number = random.randint(1, 100)

# Store number of attempts
attempts = 0

# Initial score
score = 100

# ==========================================================
# CHECK GUESS FUNCTION
# ==========================================================

def check_guess():

    global attempts
    global score
    global secret_number

    try:

        # Get user input
        guess = int(guess_entry.get())

        # Validate range
        if guess < 1 or guess > 100:

            messagebox.showwarning(
                "Invalid Range",
                "Please enter a number between 1 and 100."
            )

            return

        # Increase attempts
        attempts += 1

        # Update attempts label
        attempts_label.config(
            text=f"Attempts : {attempts}"
        )

        # --------------------------
        # Compare Numbers
        # --------------------------

        if guess < secret_number:

            hint_label.config(
                text="Hint : Too Low",
                fg="#C65D5D"
            )

            score -= 10

        elif guess > secret_number:

            hint_label.config(
                text="Hint : Too High",
                fg="#C65D5D"
            )

            score -= 10

        else:

            hint_label.config(
                text="🎉 Correct Guess!",
                fg="#2E8B57"
            )

            messagebox.showinfo(
                "Congratulations",
                f"You guessed the number in {attempts} attempts!"
            )

        # Prevent negative score
        if score < 0:
            score = 0

        # Update score label
        score_label.config(
            text=f"Score : {score}"
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid number."
        )

# ==========================================================
# NEW GAME FUNCTION
# ==========================================================

def new_game():

    global secret_number
    global attempts
    global score

    # Generate new random number
    secret_number = random.randint(1, 100)

    # Reset values
    attempts = 0

    score = 100

    # Clear entry box
    guess_entry.delete(0, END)

    # Reset labels

    hint_label.config(
        text="Hint :",
        fg="#1E3A5F"
    )

    attempts_label.config(
        text="Attempts : 0"
    )

    score_label.config(
        text="Score : 100"
    )

# ==========================================================
# MAIN WINDOW
# ==========================================================

root = Tk()

root.title("Number Guessing Game")

root.geometry("700x700")

root.resizable(False, False)

# Ink Blue Background
root.configure(bg="#1E3A5F")

# ==========================================================
# APPLICATION TITLE
# ==========================================================

title_label = Label(

    root,

    text="Number Guessing Game",

    font=("Times New Roman", 26, "bold"),

    fg="white",

    bg="#1E3A5F"

)

title_label.pack(pady=20)

# ==========================================================
# WHITE CARD
# ==========================================================

card = Frame(

    root,

    bg="white",

    padx=35,

    pady=30

)

card.pack(

    padx=30,

    pady=10,

    fill="both",

    expand=True

)

# ==========================================================
# INSTRUCTION LABEL
# ==========================================================

instruction_label = Label(

    card,

    text="I have selected a number between 1 and 100",

    font=("Cambria", 13, "bold"),

    fg="#1E3A5F",

    bg="white"

)

instruction_label.pack(pady=10)

# ==========================================================
# GUESS LABEL
# ==========================================================

guess_label = Label(

    card,

    text="Enter Your Guess",

    font=("Cambria", 12, "bold"),

    fg="#1E3A5F",

    bg="white"

)

guess_label.pack(pady=10)

# ==========================================================
# ENTRY BOX
# ==========================================================

guess_entry = Entry(

    card,

    width=25,

    font=("Cambria", 12),

    relief="solid",

    bd=1

)

guess_entry.pack(

    pady=10,

    ipady=5

)

# ==========================================================
# BUTTON FRAME
# ==========================================================

button_frame = Frame(

    card,

    bg="white"

)

button_frame.pack(pady=20)

# ==========================================================
# CHECK GUESS BUTTON
# ==========================================================

check_button = Button(

    button_frame,

    text="Check Guess",

    command=check_guess,

    width=14,

    font=("Calibri", 11, "bold"),

    bg="#2E8B57",

    fg="white",

    activebackground="#256F46",

    activeforeground="white",

    relief="flat",

    cursor="hand2"

)

check_button.grid(

    row=0,

    column=0,

    padx=10

)

# ==========================================================
# NEW GAME BUTTON
# ==========================================================

new_game_button = Button(

    button_frame,

    text="New Game",

    command=new_game,

    width=14,

    font=("Calibri", 11, "bold"),

    bg="#5E60CE",

    fg="white",

    activebackground="#4B4DB0",

    activeforeground="white",

    relief="flat",

    cursor="hand2"

)

new_game_button.grid(

    row=0,

    column=1,

    padx=10

)

# ==========================================================
# HINT LABEL
# ==========================================================

hint_label = Label(

    card,

    text="Hint :",

    font=("Cambria", 14, "bold"),

    fg="#1E3A5F",

    bg="white"

)

hint_label.pack(pady=15)

# ==========================================================
# ATTEMPTS LABEL
# ==========================================================

attempts_label = Label(

    card,

    text="Attempts : 0",

    font=("Cambria", 13, "bold"),

    fg="#1E3A5F",

    bg="white"

)

attempts_label.pack(pady=8)

# ==========================================================
# SCORE LABEL
# ==========================================================

score_label = Label(

    card,

    text="Score : 100",

    font=("Cambria", 13, "bold"),

    fg="#1E3A5F",

    bg="white"

)

score_label.pack(pady=8)

# ==========================================================
# FOOTER
# ==========================================================

footer = Label(

    root,

    text="Software Development Internship Project | Python & Tkinter",

    font=("Times New Roman", 10, "italic"),

    fg="white",

    bg="#1E3A5F"

)

footer.pack(pady=10)

# ==========================================================
# START APPLICATION
# ==========================================================

root.mainloop()