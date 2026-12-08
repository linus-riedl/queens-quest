"""
Defines the Game class which tracks everything related to the board and queens.
Defines the key functions for making moves on the board - backtrack, place_queen and mark_unsafe, as well as a helper function called find_attacker
Defines a solve() function which takes board size as input and returns a list of moves that leads to a solution.
"""

# map each difficulty to a certain amount of lives
LIVES = {"easy": 5, "medium": 3, "hard": 1}

class Game:
    def __init__(self, n, difficulty):
        self.n = n # size of board
        self.lives = LIVES[difficulty] # use the dictionary defined earlier to find the initial amount of lives based on difficulty
        self.queens = [] # being with no queens on the board
        self.unsafe = set() # keep track of (row, col) pairs marked unsafe by the user
        self.attacker = None # attacker to highlight if user makes wrong move
        self.row = 0 # current row
        self.col = 0 # current column
        self.finished = False
        self.won = False

def backtrack(game):
    if game.row == 0:
        # if we need to backtrack on the first row, there is no possible solution
        game.finished = True
        return
    # clear the "unsafe" marks of the row we're leaving
    game.unsafe = {(r, c) for r, c in game.unsafe if r != game.row}
    # move back up a row
    game.row -= 1
    # find the column of the previous queen that was placed, which did not lead to a solution
    game.col = game.queens.pop()
    game.unsafe.add((game.row, game.col)) # that square did not lead to a solution, so mark unsafe
    game.col += 1 # move to next column

def find_attacker(queens, row, col):
    # helper function which returns the first "attacker" which causes a tile to be unsafe. otherwise returns None
    for r, c in enumerate(queens[:row]):
        if c == col or abs(r - row) == abs(c - col):
            return (r, c)

def place_queen(game):
    game.queens.append(game.col) # add a queen at the current column
    if game.row == game.n - 1:
        # if queen was successfully placed on last row, solution was found
        game.finished = True
        game.won = True
    else:
        # if there's still more rows to check, move to next row and reset col
        game.row += 1
        game.col = 0

def mark_unsafe(game):
    # add current row and column to "unsafe" set, and move to next col
    game.unsafe.add((game.row, game.col))
    game.col += 1

def solve(n):
    g = Game(n, "hard") # initialize a new Game class, with board of size n. difficulty doesn't matter as it will be perfect every time.
    moves = [] # list to track each move
    while not g.finished: # until we find a solution
        if g.col >= g.n:
            # if we get to the last column and no queen has been placed, we must backtrack
            backtrack(g)
            moves.append("backtrack")
        elif find_attacker(g.queens, g.row, g.col) is None:
            # if there is no attacker, the tile is safe so place a queen
            place_queen(g)
            moves.append("place")
        else:
            # we are not at the last column, but the square is not safe, so mark as unsafe and move to next col
            mark_unsafe(g)
            moves.append("mark")
    return moves # return list of moves that led to the solution