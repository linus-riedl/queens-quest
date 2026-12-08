"""
Draws the board, queens, and "ghost queen". updated after each move.
"""

from PIL import Image, ImageDraw

TILE = 80 # tile size
# define rgb values for light and dark tiles, and the "unsafe" X symbol
LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
X_COLOR = (200, 40, 40)

def load_queen(path="queen.jpg"):
    img = Image.open(path).convert("RGBA") # open the queen image with Pillow
    img.thumbnail((TILE, TILE))   # shrinks to fit, keeps the aspect ratio
    # JPGs have no transparency, so make near-white pixels transparent
    pixels = [
        (r, g, b, 0) if r > 235 and g > 235 and b > 235 else (r, g, b, 255)
        for r, g, b, a in img.getdata()
    ]
    img.putdata(pixels)
    return img

def make_ghost(queen, opacity=0.5):
    # decreases the "alpha" value of the queen, making it appear semitransparent. This is for the current position, where a queen hasn't been placed yet.
    ghost = queen.copy()
    alpha = ghost.getchannel("A").point(lambda a: int(a * opacity))
    ghost.putalpha(alpha)
    return ghost

# make queen and ghost images
QUEEN = load_queen()
GHOST = make_ghost(QUEEN)

def draw_x(board, row, col):
    """Draw a red X inside the tile at (row, col)."""
    draw = ImageDraw.Draw(board)
    pad = TILE // 5
    left, top = col * TILE + pad, row * TILE + pad
    right, bottom = (col + 1) * TILE - pad, (row + 1) * TILE - pad
    draw.line((left, top, right, bottom), fill=X_COLOR, width=6)
    draw.line((left, bottom, right, top), fill=X_COLOR, width=6)


def render_board(game):
    size = game.n * TILE
    board = Image.new("RGB", (size, size))

    # use a nested loop to draw the board as a "collage" of squares, with alternating colours
    for row in range(game.n):
        for col in range(game.n):
            color = LIGHT if (row + col) % 2 == 0 else DARK # use %2 to decide light/dark
            tile = Image.new("RGB", (TILE, TILE), color)
            board.paste(tile, (col * TILE, row * TILE))

    # draw an X on each unsafe tile
    for row, col in game.unsafe:
        draw_x(board, row, col)

    # highlight attacker (if wrong move was made)
    if game.attacker is not None:
        r, c = game.attacker
        red = Image.new("RGB", (TILE, TILE), (220, 50, 50))
        board.paste(red, (c * TILE, r * TILE))

    # draw queens, centered in their tiles
    for row, col in enumerate(game.queens):
        x = col * TILE + (TILE - QUEEN.width) // 2
        y = row * TILE + (TILE - QUEEN.height) // 2
        board.paste(QUEEN, (x, y), QUEEN) # add a queen at the x,y position calculated above. third argument is a mask to make the background transparent

    if not game.finished and game.col < game.n:
        x = game.col * TILE + (TILE - GHOST.width) // 2
        y = game.row * TILE + (TILE - GHOST.height) // 2
        board.paste(GHOST, (x, y), GHOST) # add a ghost at the x,y position calculated above

    return board