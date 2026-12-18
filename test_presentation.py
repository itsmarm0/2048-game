"""Headless smoke tests for the Pygame application."""
import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
import pygame
import unittest
from py2048_classes import Board
from py2048_pygame import Game, WIDTH, HEIGHT


class PresentationTests(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.game = Game(seed=5)

    def tearDown(self):
        pygame.quit()

    def test_input_and_spawn(self):
        self.game.board = Board([[1,1,None,None]]+[[None]*4 for _ in range(3)])
        self.game.handle_event(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_LEFT))
        self.assertEqual(self.game.board.score,4)
        self.assertEqual(self.game.move_count,1)
        self.assertEqual(self.game.best,4)
        self.assertEqual(sum(x is not None for row in self.game.board.grid for x in row),2)
        self.game.draw()
        self.assertEqual(self.game.screen.get_size(), (WIDTH,HEIGHT))

    def test_restart(self):
        self.game.best = 200
        self.game.move_count = 5
        self.game.handle_event(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_r))
        self.assertEqual(self.game.move_count,0)
        self.assertEqual(self.game.best,200)
        self.assertEqual(sum(x is not None for row in self.game.board.grid for x in row),2)

    def test_close(self):
        self.game.handle_event(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_ESCAPE))
        self.assertFalse(self.game.running)

    def test_blocked_board(self):
        self.game.board=Board([[1,2,1,2],[2,1,2,1],[1,2,1,2],[2,1,2,1]])
        self.assertFalse(self.game.move("LEFT"))
        self.assertTrue(self.game.finished)
        self.game.draw()


if __name__ == "__main__":
    unittest.main()
