"""Draws LED Basketball Advanced: the handheld of 1979, and the new court."""
import pygame

import classic
import team
from device import CYAN, GREEN, Device
from game import HOOP, THREES
from panel import BLACK, RED, WHITE, YELLOW

WOOD = (120, 76, 40)


class Board(Device):
    CASE, TRIM = (96, 56, 30), (240, 206, 150)

    def ink(self, color):
        return WHITE if self.contrast else color

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, game, names) -> None:
        self.body(surface, (250, 136, 700, 558), (214, 170, 110), radius=30)
        left, top, wide, high = 365, 216, 68, 58
        area = pygame.Rect(left, top, 7 * wide, 5 * high)
        self.lens(surface, area.inflate(18, 18))

        def at(place):
            return (left + place[0] * wide + wide // 2,
                    top + (4 - place[1]) * high + high // 2)
        # the key, the arc and the basket
        pygame.draw.rect(surface, self.ink((226, 120, 60)),
                         (left + 2 * wide, top, 3 * wide, 3 * high), 3)
        pygame.draw.lines(surface, self.ink((110, 160, 230)), False, [
            (left + wide - 6, top), (left + wide - 6, top + 2 * high),
            (left + 2 * wide, top + 4 * high),
            (left + 5 * wide, top + 4 * high),
            (left + 6 * wide + 6, top + 2 * high),
            (left + 6 * wide + 6, top)], 3)
        self.lens(surface, (545, 144, 110, 58))
        clock = int(game.shot_clock + 0.999) if game.state in (
            *classic.MOVING, classic.FOUL) else int(game.clock + 0.999)
        self.segments_at(surface, (600, 172), f"{clock:02d}", 17)
        pygame.draw.circle(surface, self.ink((250, 150, 60)),
                           (at(classic.BASKET)[0], top - 2), 15, 4)
        choosing = game.state == classic.CHOOSE
        if not choosing:
            for place in game.defense:
                self.light(surface, at(place), "bars", RED, 11)
            self.light(surface, at(game.mate), "ring", CYAN, 13)
            self.light(surface, at(game.at), "dot", YELLOW, 13)
            if game.ball:
                self.light(surface, at(game.ball), "diamond", WHITE, 9)
        for x, name, score in ((306, names[1], game.scores[1]),
                               (894, names[0], game.scores[0])):
            self.text(surface, name, (x, 230), 15, self.ink((40, 24, 10)))
            self.segments_at(surface, (x, 266), str(score), 18)
        for i, (label, key) in enumerate((
                ("MAN 1", pygame.K_1), ("ZONE 2", pygame.K_2),
                ("PRESS 3", pygame.K_3))):
            self.key(surface, (276 + i * 100, 540, 92, 42), label, key,
                     size=16, lit=choosing)
        self.key(surface, (276, 600, 142, 60), "PASS  T", pygame.K_t)
        self.key(surface, (426, 600, 142, 60), "SHOOT", pygame.K_SPACE)
        for x, y, label, key in ((640, 580, "<", pygame.K_LEFT),
                                 (738, 540, "UP", pygame.K_UP),
                                 (738, 614, "DOWN", pygame.K_DOWN),
                                 (836, 580, ">", pygame.K_RIGHT)):
            self.key(surface, (x, y, 90, 54), label, key, size=18)

    # ---- the new games ---------------------------------------------------
    def court(self, surface, game, names, mine) -> None:
        left, top, wide, high = 285, 190, 70, 66
        area = pygame.Rect(left, top, game.COLUMNS * wide, game.ROWS * high)
        pygame.draw.rect(surface, BLACK if self.contrast else WOOD, area)
        pygame.draw.rect(surface, WHITE, area, 3)

        def at(place):
            return (left + place[0] * wide + wide // 2,
                    top + (game.ROWS - 1 - place[1]) * high + high // 2)
        # the line for three points, which goes round four steps away
        x, _ = HOOP
        box = pygame.Rect(left + (x - THREES + 1) * wide, top,
                          (THREES * 2 - 1) * wide, THREES * high)
        pygame.draw.rect(surface, self.ink((230, 210, 160)), box, 3)
        pygame.draw.circle(surface, self.ink((255, 140, 50)), at(HOOP), 26,
                           5)
        for i, place in enumerate(game.defense):
            you = i == game.you and game.you_defend
            self.light(surface, at(place), "square" if you else "bars",
                       GREEN if you else RED, 13)
        for i, place in enumerate(game.attack):
            self.light(surface, at(place), "dot" if i == game.holder
                       else "ring", YELLOW if i == game.holder else CYAN, 15)
            if mine and i != game.holder and game.state == team.LIVE \
                    and game.lane_open(i):
                self.text(surface, "OPEN", (at(place)[0], at(place)[1] - 26),
                          16, YELLOW)
        if game.ball:
            place = at(game.ball)
            if game.state == team.SHOT:
                place = at(HOOP)
            self.light(surface, place, "diamond", WHITE, 10)
        right = game.right_light()
        self.bar(surface, (1010, 200, 46, 420), game.light, team.LIGHTS,
                 (right - 1,), "SHOT")
        for y, name, score in ((190, names[0], game.scores[0]),
                               (330, names[1], game.scores[1])):
            if not game.practice:
                self.text(surface, name, (160, y), 22)
                self.segments_at(surface, (160, y + 50), str(score), 26, RED)
        if game.practice:
            self.text(surface, f"{game.good} GOOD", (160, 240), 26, YELLOW)
        else:
            self.window(surface, (160, 470), "TO SHOOT",
                        f"{int(game.shot_clock + 0.999):2d}", 22)
            if game.kind == "game":
                self.window(surface, (160, 580), f"QUARTER {game.quarter}",
                            f"{int(game.clock + 0.999):3d}", 22)
        for i, (key, name) in enumerate((
                (pygame.K_t, "T  PASS"), (pygame.K_c, "C  SCREEN"),
                (pygame.K_TAB, "TAB"))):
            self.key(surface, (390 + i * 150, 662, 140, 32), name, key,
                     size=17)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (120, 76, 40), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.circle(big, (236, 120, 40), (512, 540), 370)
    pygame.draw.circle(big, BLACK, (512, 540), 370, 18)
    pygame.draw.line(big, BLACK, (512, 170), (512, 910), 18)
    pygame.draw.line(big, BLACK, (142, 540), (882, 540), 18)
    pygame.draw.arc(big, BLACK, (-120, 230, 500, 620), -1.1, 1.1, 18)
    pygame.draw.arc(big, BLACK, (644, 230, 500, 620), 2.04, 4.24, 18)
    pygame.draw.circle(big, RED, (150, 150), 70)
    pygame.draw.circle(big, YELLOW, (874, 150), 70)
