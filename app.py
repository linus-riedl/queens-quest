"""
GUI for the app using Gradio
Connects game_logic.py and board.py
Alternates between the "title" and "game" screens by toggling the "visible" parameter
Run this file to run the app
"""
import gradio as gr
from game_logic import *
from board import render_board
import time

BOARD_SIZES = [4, 5, 6, 7, 8] # options the user can choose from
MOVES = {"place": place_queen, "mark": mark_unsafe, "backtrack": backtrack} # maps each "move" string from the solution() function in game_logic to an actual function

def start_game(size, difficulty):
    game = Game(size, difficulty)
    return (
        game,
        gr.update(visible=False),   # hide title screen
        gr.update(visible=True),    # show game screen
        render_board(game),
        f"## {hearts(game)}",       # how many lives the user has left
    )


# home button (return to title screen)
def go_home():
    return gr.update(visible=True), gr.update(visible=False)

def hearts(game):
    # returns a string containing as many heart emojis as lives the user has left
    # if no lives left, returns broken heard emoji
    return "Lives: " + "❤️" * game.lives if game.lives > 0 else "Lives: 💔"


def refresh(game, message):
    # updates the board, lives, and message at the bottom after each move
    return game, render_board(game), f"<h2 style='text-align: right;'>{hearts(game)}</h2>", message


def lose_life(game, message):
    # updates the number of lives, and finishes the game/notifies user if no lives are left
    game.lives -= 1
    if game.lives <= 0:
        game.finished = True
        message += " Out of lives!"
    return message


def start_game(size, difficulty):
    # initialize a new Game object, with the size and difficulty selected by the user
    game = Game(size, difficulty)
    return (
        gr.update(visible=False),   # hide title screen
        gr.update(visible=True),    # show game screen
        *refresh(game, "Place your first queen."),
    )


def on_place(game):
    game.attacker = None # reset "attacker" highlight - new move is being made
    if game.finished:
        # cannot place a queen if the game is over
        return refresh(game, "The game is over.")
    if game.col >= game.n:
        # cannot place a queen past the last colum. Wrong move, so lose a life
        msg = lose_life(game, "No columns left in this row. Backtrack!")
    else:
        found = find_attacker(game.queens, game.row, game.col) # check if tile is safe
        if found is not None:
            # if not safe, this is a wrong move
            game.attacker = found
            msg = lose_life(game, "That square is under attack!")
        else:
            # if safe, place the queen and check if the game has been won yet
            place_queen(game)
            msg = "You win!" if game.won else "Queen placed."
    # refresh the board, lives and message
    return refresh(game, msg)


def on_mark(game):
    game.attacker = None # reset attacker highlight
    if game.finished:
        # can't mark as unsafe if the game is done
        return refresh(game, "The game is over.")
    if game.col >= game.n:
        # must backtrack here. Wrong move, so lose a life and update message
        msg = lose_life(game, "Nothing left to mark. Backtrack!")
    elif find_attacker(game.queens, game.row, game.col) is None:
        # if the square is actually safe, this is a wrong move
        msg = lose_life(game, "That square is actually safe!")
    else:
        # otherwise, the user is right so update accordingly
        mark_unsafe(game)
        msg = "Correct, that square is attacked."
    return refresh(game, msg)


def on_backtrack(game):
    game.attacker = None # reset attacker highlight
    if game.finished:
        # can't backtrack if the game is done
        return refresh(game, "The game is over.")
    if game.col < game.n:
        # not allowed to backtrack before checking each square in the row
        msg = lose_life(game, "There are still squares to check in this row.")
    else:
        # otherwise, the move is allowed so backtrack
        backtrack(game)
        msg = "Backtracked."
    return refresh(game, msg)

# unlock new board sizes after winning
def update_unlocks(game, unlocked):
    if game.won:
        unlocked = max(unlocked, min(game.n + 1, max(BOARD_SIZES)))
    return (unlocked, *[gr.update(interactive=(n <= unlocked)) for n in BOARD_SIZES])

# when user clicks "Show Solution"
def show_solution(game):
    replay = Game(game.n, "hard") # initialize a fresh board - the player's game is untouched
    yield render_board(replay), "Showing a solution..."
    time.sleep(0.5) # pause for half a second between each move
    for move in solve(game.n): # iterate through each move, calling the function to demonstrate it
        MOVES[move](replay)
        yield render_board(replay), f"Move: {move}"
        time.sleep(0.5)
    yield render_board(replay), "Solution found!" # update message and stop when solkution has been found



# GUI with gradio
with gr.Blocks() as app:
    game_state = gr.State()
    size_state = gr.State(4) # start with board size of 4
    unlocked_state = gr.State(4) # track largest unlocked board size

    # display a title and subtitle
    gr.HTML("<h1 style='text-align: center;'>Queen's Quest</h1>")
    gr.HTML("<h3 style='text-align: center;'>Learn backtracking through the famous N-queens problem!</h3>")

    # ---------- title screen ----------
    with gr.Column(visible=True) as title_screen:
        with gr.Group():
            gr.Markdown("**Select Board Dimensions:**")
            with gr.Row():
                size_buttons = []
                for n in BOARD_SIZES:
                    btn = gr.Button(str(n), interactive=(n == 4))
                    size_buttons.append(btn)
            chosen_text = gr.Markdown("Selected: 4")
            difficulty = gr.Radio(
                ["easy", "medium", "hard"], value="medium", label="Select Difficulty:"
            )
        play_btn = gr.Button("Play", variant="primary")

    # ---------- game screen ----------
    with gr.Column(visible=False) as game_screen:
        with gr.Row():
            with gr.Column(scale=1):
                lives_text = gr.HTML("<h2 style='text-align: right;'>Lives: ❤️❤️❤️</h2>")
            with gr.Column(scale=3):
                board = gr.Image(label="Board", interactive=False)
                status = gr.Markdown("")
            with gr.Column(scale=1):
                place_btn = gr.Button("Place queen")
                mark_btn = gr.Button("Mark unsafe")
                backtrack_btn = gr.Button("Backtrack")
                home_btn = gr.Button("Home")
                solution_btn = gr.Button("Show solution")

    # ---------- events ----------
    for n, btn in zip(BOARD_SIZES, size_buttons):
        btn.click(
            lambda n=n: (n, f"Selected: {n}"),
            outputs=[size_state, chosen_text],
        )

    game_outputs = [game_state, board, lives_text, status]

    # this is necessary so the solution can be cancelled when other buttons are pressed
    solution_event = solution_btn.click(
        show_solution,
        inputs=game_state,
        outputs=[board, status],
    )

    play_btn.click(
        start_game,
        inputs=[size_state, difficulty],
        outputs=[title_screen, game_screen, *game_outputs],
    )
    place_btn.click(on_place, inputs=game_state, outputs=game_outputs,
                    cancels=[solution_event]).then(
        update_unlocks,
        inputs=[game_state, unlocked_state],
        outputs=[unlocked_state, *size_buttons],
    )
    mark_btn.click(on_mark, inputs=game_state, outputs=game_outputs,
                cancels=[solution_event])
    backtrack_btn.click(on_backtrack, inputs=game_state, outputs=game_outputs,
                        cancels=[solution_event])
    home_btn.click(go_home, outputs=[title_screen, game_screen],
                cancels=[solution_event])

app.launch()