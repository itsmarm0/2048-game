"""Board and tile model for the academic tile-merging project."""
import random

class Tile:
    

    def __init__(self, tile_value):
        self._value = tile_value
        self._has_merged = False

    def __repr__(self):
        return str("Tile({})".format(self._value))
    
    def set_value(self, value):
        self._value = value

    def inc_value(self):
        self._value = self._value + 1
        self._has_merged = True

    def has_merged(self):
        return self._has_merged

    def reset_merged(self):
        self._has_merged = False

    def get_value(self):
        return self._value

    def get_tile_value(self):
        return 2 ** self._value

    def __str__(self):
        v = self._value
        return f'{v:x}'

class Board:

    def __init__(self, initial_state=None, initial_score=0, initial_merge_count=0, *, rng=None):
        """Initialise the Board."""
        if initial_state is None:
            self.grid = [
                [None, None, None, None],
                [None, None, None, None],
                [None, None, None, None],
                [None, None, None, None]
            ]
        else:
            if len(initial_state) != 4 or any(len(row) != 4 for row in initial_state):
                raise ValueError("Board state must be a 4 × 4 grid")
            if any(value is not None and (type(value) is not int or value < 1)
                   for row in initial_state for value in row):
                raise ValueError("Tile exponents must be positive integers or None")
            grid = []
            for row in initial_state:
                new_row = []
                for element in row:
                    if element is None:
                        new_row.append(None)
                    else:
                        new_row.append(Tile(element))
                grid.append(new_row)
            self.grid = grid
        self.rng = rng if rng is not None else random.Random()
        self.score = initial_score
        self.merge_count = initial_merge_count
    
    def __repr__(self):
        state = self.export_state()
        score = self.score
        merge_count = self.merge_count
        return str("state={}, score={}, merge_count={}".format(state, score, merge_count))

    def __str__(self):
        """Print out full state of the Board."""
        return_string = self.print_metrics() + "\n"
        return_string = return_string + self.print_board()
        return return_string

    def add_random_tiles(self, n):
        """Add up to n tiles without retry loops; return whether any were added."""
        if type(n) is not int or n < 0:
            raise ValueError("Tile count must be a non-negative integer")
        empty = [(r, c) for r in range(4) for c in range(4)
                 if self.grid[r][c] is None]
        selected = self.rng.sample(empty, min(n, len(empty)))
        for r, c in selected:
            self.grid[r][c] = Tile(2 if self.rng.random() < 0.2 else 1)
        return bool(selected)

    @staticmethod
    def _merge_line(line):
        """Combine equal adjacent exponents once, toward the front of a line."""
        values = [value for value in line if value is not None]
        result, points, merges = [], 0, 0
        i = 0
        while i < len(values):
            value = values[i]
            if i + 1 < len(values) and value == values[i + 1]:
                value += 1
                points += 2 ** value
                merges += 1
                i += 2
            else:
                i += 1
            result.append(value)
        return result + [None] * (4 - len(result)), points, merges

    def make_move(self, move):
        """Slide in a direction; update score only for actual merges."""
        if move not in ("UP", "DOWN", "LEFT", "RIGHT"):
            return False
        before = self.export_state()
        after = [[None] * 4 for _ in range(4)]
        points = merges = 0
        for index in range(4):
            if move in ("LEFT", "RIGHT"):
                coords = [(index, i) for i in range(4)]
            else:
                coords = [(i, index) for i in range(4)]
            if move in ("RIGHT", "DOWN"):
                coords.reverse()
            result, gained, count = self._merge_line([before[r][c] for r, c in coords])
            for (r, c), value in zip(coords, result):
                after[r][c] = value
            points += gained
            merges += count
        if after == before:
            return False
        self.grid = [[Tile(value) if value is not None else None for value in row]
                     for row in after]
        self.score += points
        self.merge_count += merges
        return True

    def has_available_moves(self):
        """A move is available if a tile can slide or adjacent tiles can merge."""
        state = self.export_state()
        if all(value is None for row in state for value in row):
            return False
        if not self.is_board_full():
            return True
        return any(
            (r < 3 and state[r][c] == state[r + 1][c]) or
            (c < 3 and state[r][c] == state[r][c + 1])
            for r in range(4) for c in range(4)
        )

    def is_empty(self, x, y):
        return self.grid[y][x] is None

    def is_board_full(self):
        for row in self.grid:
            for tile in row:
                if tile is None:
                    return False
        return True

    def print_board(self):
        """Create a user friendly view of the Board."""
        cell_padding = 8
        board_string = ""
        for row in self.grid:
            board_string = board_string + ("-" * (((cell_padding + 1) * 4) + 1)) + "\n"
            board_string = board_string + "|"
            for tile in row:
                if tile is None:
                    board_string = board_string + (" " * cell_padding) + "|"
                else:
                    tile_value = tile.get_tile_value()
                    board_string = board_string + str("{: ^{padding}}".format(tile_value, padding=cell_padding)) + "|"
            board_string = board_string + "\n"
        board_string = board_string + ("-" * (((cell_padding + 1) * 4) + 1))
        return board_string

    def print_metrics(self):
        """Create user friendly summary of the metrics for the board."""
        max_tile_value, max_row_idx, max_tile_idx = self.get_max_tile()
        if max_row_idx is None:
            return f"Score:{self.score}, Merge count:{self.merge_count}, Max tile:0, Max tile coords:N/A"
        board_metrics = str("Score:{}, Merge count:{}, Max tile:{}, Max tile coords:({},{})".format(self.score, self.merge_count, max_tile_value, max_row_idx + 1, max_tile_idx + 1))
        return board_metrics

    def reset_tile_merges(self):
        for row in self.grid:
            for tile in row:
                tile and tile.reset_merged()
    
    def get_max_tile(self):
        """Returns the value of the maximum tile on the board, along with its coordinates."""
        max_tile_value = 0
        max_row_idx = None
        max_tile_idx = None
        for row_idx, row in enumerate(self.grid):
            for tile_idx, tile in enumerate(row):
                if tile is not None:
                    tile_value = tile.get_tile_value()
                    if tile_value > max_tile_value:
                        max_tile_value = tile_value
                        max_row_idx = row_idx
                        max_tile_idx = tile_idx
        return max_tile_value, max_row_idx, max_tile_idx

    def export_state(self):
        grid = []
        for row in self.grid:
            new_row = []
            for element in row:
                if element is None:
                    new_row.append(None)
                else:
                    new_row.append(element.get_value())
            grid.append(new_row)
        return grid

