import sys


def _draw_rectangle(x, y, top_left, top_right, bottom_left, bottom_right, horizontal, vertical, collapse=None):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""
        for col in range(x):
            if collapse is not None and (x == 1 or y == 1):
                line += collapse
            elif row == 0 and col == 0:
                line += top_left
            elif row == 0 and col == x - 1:
                line += top_right
            elif row == y - 1 and col == 0:
                line += bottom_left
            elif row == y - 1 and col == x - 1:
                line += bottom_right
            elif row == 0 or row == y - 1:
                line += horizontal
            elif col == 0 or col == x - 1:
                line += vertical
            else:
                line += " "
        print(line)


def rush(x, y):
    _draw_rectangle(
        x, y,
        top_left='/',
        top_right='\\',
        bottom_left='\\',
        bottom_right='/',
        horizontal='*',
        vertical='*',
        collapse='*',
    )
