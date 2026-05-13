from pathlib import Path
import turtle

import pandas as pd


BASE_DIR = Path(__file__).parent
IMAGE_PATH = BASE_DIR / "blank_states_img.gif"
STATES_PATH = BASE_DIR / "50_states.csv"
MISSED_STATES_PATH = BASE_DIR / "missed_states.csv"


def save_missed_states(all_states, guessed_states):
    missing_states = [state for state in all_states if state not in guessed_states]
    pd.DataFrame({"state": missing_states}).to_csv(MISSED_STATES_PATH, index=False)


screen = turtle.Screen()
screen.title("U.S. States Game")
screen.addshape(str(IMAGE_PATH))
turtle.shape(str(IMAGE_PATH))

data = pd.read_csv(STATES_PATH)
all_states = data["state"].to_list()
guessed_states = []

while len(guessed_states) < len(all_states):
    answer = screen.textinput(
        title=f"{len(guessed_states)}/{len(all_states)} States Guessed",
        prompt="Name a state, or type 'Exit' to close:",
    )

    if answer is None:
        save_missed_states(all_states, guessed_states)
        break

    answer_state = answer.strip().title()

    if answer_state == "Exit":
        save_missed_states(all_states, guessed_states)
        break

    if answer_state in all_states and answer_state not in guessed_states:
        guessed_states.append(answer_state)

        state_data = data[data["state"] == answer_state]
        x = state_data["x"].item()
        y = state_data["y"].item()

        writer = turtle.Turtle()
        writer.hideturtle()
        writer.penup()
        writer.goto(x, y)
        writer.write(answer_state, align="center", font=("Arial", 8, "normal"))

screen.mainloop()
