"""Pygame presentation layer for the existing tile-merging board model."""
import argparse
import random
import pygame
from py2048_classes import Board

WIDTH, HEIGHT = 850, 620
BACKGROUND = "#101a23"
PANEL = "#182933"
GRID = "#263e49"
EMPTY = "#20343e"
INK = "#e7f2ed"
MUTED = "#9bb5bb"
ACCENT = "#a7e2c3"
PALETTE = [
    ("#a7e2c3", "#183e36"), ("#74cbbd", "#113c40"),
    ("#439caa", "#102c39"), ("#386e9e", "#ffffff"),
    ("#655eaa", "#ffffff"), ("#ae78b6", "#281b36"),
    ("#df9e84", "#422a30"), ("#efd19e", "#493c24"),
    ("#d1dc8a", "#353b18"), ("#e9ebbf", "#323c28"),
]
DIRECTIONS = {
    pygame.K_UP: "UP", pygame.K_w: "UP",
    pygame.K_DOWN: "DOWN", pygame.K_s: "DOWN",
    pygame.K_LEFT: "LEFT", pygame.K_a: "LEFT",
    pygame.K_RIGHT: "RIGHT", pygame.K_d: "RIGHT",
}


class Game:
    """Own the session and render it; the Board owns movement and scoring."""

    def __init__(self, seed=None):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tile Lab — Number Puzzle")
        self.rng = random.Random(seed)
        self.best = 0
        self.running = True
        self.fonts = {size: pygame.font.Font(None, size)
                      for size in (22, 25, 30, 36, 42, 58)}
        self.restart_button = pygame.Rect(573, 465, 245, 50)
        self.restart()

    def restart(self):
        self.board = Board(rng=self.rng)
        self.board.add_random_tiles(2)
        self.move_count = 0
        self.finished = False

    def move(self, direction):
        if self.finished:
            return False
        changed = self.board.make_move(direction)
        if changed:
            self.board.add_random_tiles(1)
            self.move_count += 1
            self.best = max(self.best, self.board.score)
        self.finished = not self.board.has_available_moves()
        return changed

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.running = False
            elif event.key == pygame.K_r:
                self.restart()
            elif event.key in DIRECTIONS:
                self.move(DIRECTIONS[event.key])
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.restart_button.collidepoint(event.pos):
                self.restart()

    def rect(self, color, bounds, radius=12):
        pygame.draw.rect(self.screen, color, bounds, border_radius=radius)

    def label(self, text, pos, size=25, color=INK, center=False):
        rendered = self.fonts[size].render(str(text), True, color)
        bounds = rendered.get_rect(center=pos) if center else rendered.get_rect(topleft=pos)
        self.screen.blit(rendered, bounds)

    def draw(self):
        self.screen.fill(BACKGROUND)
        self.label("TILE / LAB", (32, 25), 58)
        self.label("NUMBER PUZZLE", (35, 82), 22, MUTED)
        self.rect(PANEL, (32, 118, 510, 474), 16)
        self.rect(PANEL, (558, 118, 276, 474), 16)
        self.rect(GRID, (47, 133, 480, 444), 12)
        for r, row in enumerate(self.board.export_state()):
            for c, value in enumerate(row):
                x, y = 57 + c * 117, 143 + r * 108
                fill, ink = PALETTE[min(value-1, len(PALETTE)-1)] if value else (EMPTY, MUTED)
                self.rect(fill, (x, y, 107, 98), 10)
                if value:
                    number = str(2 ** value)
                    size = 42 if len(number) <= 4 else 30 if len(number) <= 6 else 22
                    self.label(number, (x + 53, y + 49), size, ink, center=True)
        self.label("CURRENT SCORE", (577, 139), 22, MUTED)
        self.rect(GRID, (573, 165, 245, 63))
        self.label(self.board.score, (589, 179), 42)
        self.label("SESSION BEST", (577, 246), 22, MUTED)
        self.label(self.best, (577, 271), 36, ACCENT)
        self.label("Moves", (577, 321), 25, MUTED)
        self.label(self.move_count, (753, 321), 25)
        self.label("Merges", (577, 352), 25, MUTED)
        self.label(self.board.merge_count, (753, 352), 25)
        self.label("Highest tile", (577, 383), 25, MUTED)
        self.label(self.board.get_max_tile()[0], (753, 383), 25)
        status = "No moves left" if self.finished else (
            "Target reached!" if self.board.get_max_tile()[0] >= 2048 else "Combine matching tiles")
        self.label(status, (577, 421), 25, ACCENT)
        self.rect(ACCENT, self.restart_button)
        self.label("New game  /  R", self.restart_button.center, 30, "#183e36", center=True)
        self.label("Arrows / WASD to move", (577, 529), 22, MUTED)
        self.label("Esc to quit", (577, 552), 22, MUTED)
        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        while self.running:
            for event in pygame.event.get():
                self.handle_event(event)
            self.draw()
            clock.tick(60)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, help="Reproducible random tile sequence")
    args = parser.parse_args()
    pygame.init()
    try:
        Game(args.seed).run()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
