import itertools
import random
import unittest
from py2048_classes import Board, Tile

def board_with(line, direction):
    state = [[None]*4 for _ in range(4)]
    for i, value in enumerate(line):
        r, c = {"LEFT": (0, i), "RIGHT": (0, 3-i),
                "UP": (i, 0), "DOWN": (3-i, 0)}[direction]
        state[r][c] = value
    return state


class BoardTests(unittest.TestCase):
    def test_empty_metrics(self):
        self.assertIn("N/A", Board().print_metrics())

    def test_invalid_states(self):
        for state in ([[None]], [[0]*4]*4, [[True]*4]*4):
            with self.assertRaises(ValueError):
                Board(state)

    def test_tile_flags_are_independent(self):
        a, b = Tile(1), Tile(1)
        a.inc_value()
        self.assertFalse(b.has_merged())

    def test_first_tile_travels_to_far_edge(self):
        for direction in ("LEFT", "RIGHT", "UP", "DOWN"):
            with self.subTest(direction=direction):
                board = Board(board_with([None,None,None,1], direction))
                self.assertTrue(board.make_move(direction))
                self.assertEqual(board.export_state(), board_with([1,None,None,None], direction))

    def test_merge_once_and_score(self):
        for direction in ("LEFT", "RIGHT", "UP", "DOWN"):
            with self.subTest(direction=direction):
                board = Board(board_with([1,1,2,2], direction))
                self.assertTrue(board.make_move(direction))
                self.assertEqual(board.export_state(), board_with([2,3,None,None], direction))
                self.assertEqual((board.score,board.merge_count),(12,2))

    def test_four_identical_tiles(self):
        board = Board(board_with([1,1,1,1], "LEFT"))
        board.make_move("LEFT")
        self.assertEqual(board.export_state()[0],[2,2,None,None])
        self.assertEqual(board.score,8)

    def test_triple_with_gap(self):
        board = Board(board_with([1,None,1,1], "LEFT"))
        board.make_move("LEFT")
        self.assertEqual(board.export_state()[0],[2,1,None,None])

    def test_noop_and_invalid_direction(self):
        board = Board(board_with([1,2,None,None], "LEFT"), initial_score=14)
        initial = board.export_state()
        self.assertFalse(board.make_move("LEFT"))
        self.assertFalse(board.make_move("INVALID"))
        self.assertEqual(board.score,14)
        self.assertEqual(board.export_state(),initial)

    def test_spawn_clamps_to_capacity(self):
        state = [[1]*4 for _ in range(4)]
        state[-1][-1] = None
        board = Board(state)
        self.assertTrue(board.add_random_tiles(100))
        self.assertTrue(board.is_board_full())
        self.assertFalse(board.add_random_tiles(1))

    def test_spawn_seed_repeatability(self):
        a,b = Board(rng=random.Random(5)),Board(rng=random.Random(5))
        a.add_random_tiles(2); b.add_random_tiles(2)
        self.assertEqual(a.export_state(),b.export_state())
        self.assertIn(a.get_max_tile()[0], (2,4))
        self.assertFalse(a.add_random_tiles(0))
        with self.assertRaises(ValueError):
            a.add_random_tiles(-1)

    def test_game_over(self):
        board=Board([[1,2,1,2],[2,1,2,1],[1,2,1,2],[2,1,2,1]])
        self.assertFalse(board.has_available_moves())
        board.grid[0][0] = Tile(2)
        self.assertTrue(board.has_available_moves())
        board.grid[0][0] = None
        self.assertTrue(board.has_available_moves())
        self.assertFalse(Board().has_available_moves())

    def test_exhaustive_line_invariants(self):
        for line in itertools.product([None,1,2,3],repeat=4):
            for direction in ("LEFT","RIGHT","UP","DOWN"):
                with self.subTest(line=line,direction=direction):
                    board=Board(board_with(line,direction))
                    changed=board.make_move(direction)
                    before=board_with(line,direction)
                    after=board.export_state()
                    total=lambda state: sum(2**v for row in state for v in row if v is not None)
                    count=lambda state: sum(v is not None for row in state for v in row)
                    self.assertEqual(total(before),total(after))
                    self.assertEqual(count(before)-count(after),board.merge_count)
                    self.assertEqual(changed,before!=after)
                    self.assertLessEqual(board.merge_count,2)

if __name__ == "__main__":
    unittest.main()
