# The AI plays a block puzzle: Vision AI sees the board, this script picks the move, AppsMobs moves the finger.
# Before you run it: open the game on the phone and start a round.
import itertools, time
from functools import lru_cache

MODEL = "Block Puzzle"      # Vision AI project, with 3 classes: board, block, piece
MAX_TIME = 60 * 60          # maximum playing time, in seconds

# ---------- 1. SEE: the screen becomes an 8 x 8 grid and 3 pieces ----------
def look():
    objects = smart_detect([], model=MODEL, conf=0.5, max_results=150)
    boards = [o for o in objects if o["label"] == "board"]
    if not boards:
        return None
    x0, y0, x1, y1 = boards[0]["box"]
    cell = (x1 - x0) / 8
    grid = 0
    small = []
    for o in objects:
        x, y = o["center"]
        if o["label"] == "block" and x0 < x < x1 and y0 < y < y1:
            grid |= 1 << 8 * int((y - y0) / cell) + int((x - x0) / cell)
        elif o["label"] == "piece" and y > y1:
            small.append((x, y))
    pieces = []
    for n in range(3):                                     # one piece per third of the screen
        third = [p for p in small if int((p[0] - x0) / (x1 - x0) * 3) == n]
        if third:
            pieces.append(read_piece(third, cell * 0.447))
    return (x0, y0, cell), grid, pieces

def read_piece(points, side):
    left, top = min(p[0] for p in points), min(p[1] for p in points)
    cells = {(round((y - top) / side), round((x - left) / side)) for x, y in points}
    h, w = 1 + max(i for i, j in cells), 1 + max(j for i, j in cells)
    center = left + (w - 1) * side / 2, top + (h - 1) * side / 2
    return sum(1 << 8 * i + j for i, j in cells), h, w, center

# ---------- 2. DECIDE: try every order, keep the combos alive ----------
ALL = (1 << 64) - 1
COLUMNS = [0x0101010101010101 << j for j in range(8)]
LINES = [0xFF << 8 * i for i in range(8)] + COLUMNS
LEFT, RIGHT = COLUMNS[0], COLUMNS[7]
POINTS = [0, 1, 2, 6, 12, 20, 30]

def shape(*rows):
    return sum(1 << 8 * i + j for i, r in enumerate(rows) for j, c in enumerate(r) if c == "X"), len(rows), len(rows[0])

HARD = [(shape("XXX", "XXX", "XXX"), 9), (shape("XXXXX"), 6), (shape(*"XXXXX"), 6), (shape("XXX", "XXX"), 5),
        (shape("XX", "XX", "XX"), 5), (shape("XXXX"), 4), (shape(*"XXXX"), 4), (shape("XXX", "X..", "X.."), 3),
        (shape("XXX", "..X", "..X"), 3), (shape("X..", "X..", "XXX"), 3), (shape("..X", "..X", "XXX"), 3), (shape("XX", "XX"), 3)]

@lru_cache(None)
def spots(form, h, w):
    return [(form << 8 * i + j, i, j) for i in range(9 - h) for j in range(9 - w)]

def clear(g):
    full = [r for r in LINES if g & r == r]
    for r in full:
        g &= ~r
    return g, len(full)

def count(g):
    """Number of filled cells (works with every Python version)."""
    return bin(g).count("1")

@lru_cache(100000)
def score(g):
    """The higher it is, the more room is left for the difficult pieces."""
    empty = ~g & ALL
    edges = (count((empty & ~RIGHT) & (g >> 1)) + count((g & ~RIGHT) & (empty >> 1))
             + count(empty & (g >> 8)) + count(g & (empty >> 8)))
    alone = empty & ~(((empty & ~RIGHT) << 1) | ((empty & ~LEFT) >> 1) | (empty << 8) | (empty >> 8)) & ALL
    total = 1.5 * count(empty) - 1.6 * edges - 7 * count(alone)
    for (form, h, w), weight in HARD:
        free = sum(1 for m, _, _ in spots(form, h, w) if not g & m)
        total += weight * (min(free, 4) if free else -6)
    return total + 3 * sum(count(g & r) >= 5 for r in LINES)

def next_combo(combo, dry, n):
    """The combo breaks after more than 3 pieces without clearing a line."""
    if n:
        return combo + n, 0
    return (combo, dry + 1) if dry < 3 else (0, 0)

def value(state, gain):
    g, combo, dry = state
    return score(g) + 6 * gain + (120 * (1, .85, .6, .25)[dry] if combo else 0)

def choose(g, pieces, combo, dry):
    best, move = None, None
    for order in itertools.permutations(range(len(pieces))):
        states = {(g, combo, dry): (0, None)}
        for k in order:
            following = {}
            for (a, co, dr), (gain, first) in states.items():
                for m, i, j in spots(*pieces[k][:3]):
                    if a & m:
                        continue
                    b, n = clear(a | m)
                    s, v = (b, *next_combo(co, dr, n)), gain + POINTS[min(n, 6)] * (1 if co else .3)
                    if s not in following or following[s][0] < v:
                        following[s] = (v, first or (k, i, j))
            states = dict(sorted(following.items(), key=lambda s: -value(s[0], s[1][0]))[:50])
        for s, (gain, first) in states.items():
            if best is None or value(s, gain) > best:
                best, move = value(s, gain), first
    return move

# ---------- 3. PLAY: the piece moves 1.5 times faster than the finger ----------
def place(board, piece, i, j):
    x0, y0, cell = board
    form, h, w, (px, py) = piece
    x, y = x0 + (j + w / 2) * cell, y0 + (i + h / 2) * cell
    swipe(int(px), int(py), int(px + (x - px) / 1.5), int(py + (y + 2.25 * cell - py) / 1.5), duration_ms=300)

combo = dry = placed = misses = 0
expected = None
end = time.time() + MAX_TIME
log("The AI is looking at the screen...")
while time.time() < end:
    seen = look()
    if seen is None or not seen[2] or (expected is not None and seen[1] != expected and misses < 3):
        misses += 1                                        # animation running, or another screen
        if misses > 10:
            log("The board is no longer visible: stopping.")
            break
        wait(0.4)
        continue
    board, grid, pieces = seen
    move = choose(grid, pieces, combo, dry)
    if move is None:                                       # they do not all fit: place at least one piece
        for k, p in enumerate(pieces):
            c = choose(grid, [p], combo, dry)
            if c:
                move = (k, c[1], c[2])
                break
    if move is None:
        misses += 1
        if misses > 5:
            log("No room left: game finished.")
            break
        wait(0.7)
        continue
    k, i, j = move
    place(board, pieces[k], i, j)
    expected, n = clear(grid | pieces[k][0] << 8 * i + j)
    combo, dry = next_combo(combo, dry, n)
    placed, misses = placed + 1, 0
    log(f"Piece {placed}: row {i + 1}, column {j + 1}" + (f"  ->  {n} line(s), combo {combo}" if n else ""))
    wait(0.9 if n else 0.25)
log(f"{placed} pieces placed")
