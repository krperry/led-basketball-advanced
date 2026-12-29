"""The original: steps, passes, shots, fouls, clocks and three defenses."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (CHOOSE, DEFENSES, FOUL, GREEN, LIVE, LOOSE, MAN,
                     OVER, POINTS, PRESS, READY, RED, SPOTS, YELLOW, ZONE,
                     ZONES, Basketball, area)


def live(at=(3, 0), defense=(), mate=(6, 0), kind=ZONE, **how):
    """Play goes on, and nobody else moves."""
    game = Basketball(**how)
    game.possession(0)
    game.set_defense(kind)
    game.start()
    game.at, game.mate, game.defense = at, mate, list(defense)
    game.wait = game.run_wait = 99
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_visitor_starts_after_home_chose_its_defense():
    game = Basketball()
    assert game.state == CHOOSE and game.team == 1
    game.step((0, 1))
    assert game.state == CHOOSE
    game.set_defense(MAN)
    assert game.state == READY and tuple(game.defense) == SPOTS
    game.step((-1, 0))
    assert game.state == LIVE and game.at == (2, 0)


def test_seventeen_places_to_shoot_from():
    assert len(POINTS) == 17
    assert sum(p == 3 for p in POINTS.values()) == 5


@pytest.mark.parametrize("place", [(x, y) for x in range(7)
                                   for y in range(5)])
def test_an_open_shot_goes_in_from_the_right_places(place):
    game = live(place)
    game.rng.random = lambda: 0.99       # no foul
    game.shoot()
    game.update(1.2)
    assert game.scores[0] == POINTS.get(place, 0)
    assert (game.team == 1) == (place in POINTS)


def test_a_defender_blocks_and_the_ball_is_loose():
    game = live((3, 2), [(3, 3)])
    game.rng.random = lambda: 0.99
    assert not game.open_shot
    game.shoot()
    game.update(0.13)
    assert "blocked" in kinds(game) and game.state == LOOSE
    game.update(0.5)                     # he has it, so it is lost
    assert game.team == 1


def test_the_one_who_runs_to_a_loose_ball_has_it():
    game = live((2, 2))
    game.set_loose((3, 2))
    game.run_loose((1, 0))
    assert game.state == LIVE and game.at == (3, 2)


@pytest.mark.parametrize("mate, defense, result", [
    ((3, 4), (), "caught"), ((6, 3), (), "caught"),
    ((3, 4), ((3, 1),), "caught"),       # too close to jump
    ((3, 4), ((3, 2),), "turnover"),
    ((5, 1), (), "turnover")])           # not on a line: it goes out
def test_passes(mate, defense, result):
    game = live(mate=mate, defense=defense)
    game.throw()
    game.update(1)
    assert result in kinds(game)
    if result == "caught":
        assert game.at == mate and game.mate == (3, 0)


def test_nobody_steps_on_another():
    game = live(defense=[(3, 1)])
    game.step((0, 1))
    assert game.at == (3, 0) and kinds(game) == ["bump"]
    game.step((0, -1))
    assert kinds(game) == ["edge"]


def test_fouls_and_free_throws():
    game = live((3, 3))
    game.rng.random = lambda: 0.1        # below a quarter: a foul
    game.shoot()
    game.update(1)
    assert game.state == FOUL and game.scores == [2, 0] and game.throws == 1
    game.shoot()
    assert game.scores == [3, 0] and game.team == 1
    game = live((3, 3))
    game.rng.random = lambda: 0.1
    game.shoot()
    game.rng.random = lambda: 0.9
    game.update(1)
    assert game.throws == 2
    game.shoot()
    game.shoot()                         # both missed: play goes on
    assert game.state == LOOSE and game.team == 0


def test_the_clocks():
    game = live((0, 0))
    game.update(16.7)
    assert game.team == 0
    game.update(0.2)                     # 24 of its short seconds
    assert ("turnover", "24 seconds") in game.events and game.team == 1
    game = live((3, 2))
    game.update(2.2)
    assert ("turnover", "3 seconds") in game.events


def test_quarters_and_overtime():
    game = live()
    game.clock = 0.01
    game.update(0.2)
    assert game.quarter == 2 and game.team == 0 and game.state == CHOOSE
    game = live()
    game.quarter, game.clock = 4, 0.01
    game.update(0.2)
    assert game.quarter == 5 and game.clock == 5
    game = live()
    game.quarter, game.clock, game.scores = 4, 0.01, [10, 8]
    game.update(0.2)
    assert game.state == OVER


def test_areas():
    assert [area(p) for p in ((3, 3), (3, 1), (1, 4), (0, 3), (3, 0))] == [
        RED, YELLOW, YELLOW, GREEN, GREEN]


@pytest.mark.parametrize("kind", DEFENSES)
def test_the_defense_keeps_to_its_plan(kind):
    game = live(defense=SPOTS, kind=kind, seed=3)
    left_zone = set()
    for step in range(400):
        game.at = (step // 40 % 7, step // 60 % 5)
        if game.at in game.defense:
            continue
        before = list(game.defense)
        game.move_defense()
        moves = [max(abs(a[0] - b[0]), abs(a[1] - b[1]))
                 for a, b in zip(before, game.defense)]
        assert sum(moves) <= 1 and len(set(game.defense)) == 5
        left_zone |= {i for i, (d, ((a, b), (c, e))) in enumerate(
            zip(game.defense, ZONES))
            if i != 2 and not (a <= d[0] <= b and c <= d[1] <= e)}
    assert left_zone <= {ZONE: set(), MAN: {0, 1},
                         PRESS: set(range(5))}[kind]
    assert bool(left_zone) == (kind != ZONE)


def test_the_team_mate_runs_and_stays_on_the_court():
    game = live(seed=1)
    game.run_wait = 0
    places = set()
    for _ in range(40):
        game.move_mate()
        places.add(game.mate)
    assert len(places) >= 2
    assert all(0 <= x < 7 and 0 <= y < 5 for x, y in places)


def test_a_whole_game_ends():
    game = Basketball("professional", (0, 1), 3)
    while game.state != OVER:
        game.update(5)
        assert game.ticks < 600_000
    assert max(game.scores) > 0


def test_a_player_who_only_listens_scores(tmp_path):
    """The bot walks about, and shoots when it hears the two bells."""
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("The original game", 5)
    game, turn = app.now.game, 0
    while game.quarter == 1:
        app.played.clear()
        run_for(app, 0.35)
        if game.state == CHOOSE:
            app.key(pygame.K_2)
        elif game.team == 0 and heard(app, "shot_open") \
                or game.state == FOUL and game.team == 0:
            app.key(pygame.K_SPACE)
        elif game.team == 0:
            turn += 1
            key = (pygame.K_UP, pygame.K_LEFT, pygame.K_UP, pygame.K_RIGHT,
                   pygame.K_DOWN, pygame.K_RIGHT, pygame.K_UP,
                   pygame.K_LEFT)[turn % 8]
            app.key(key)
            app.key_up(key)
        assert game.ticks < 200_000
    assert game.scores[0] >= 2


def test_two_arrows_make_a_diagonal_step(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("The original game", 5)
    game = app.now.game
    game.possession(0)
    game.defense = []
    app.key(pygame.K_UP)
    app.key(pygame.K_LEFT)
    run_for(app, 0.1)
    assert game.at == (2, 1)
    app.key_up(pygame.K_UP)
    app.key_up(pygame.K_LEFT)
    app.key(pygame.K_PAGEUP)
    run_for(app, 0.1)
    assert game.at == (3, 2)


def test_the_defense_is_not_told_to_the_one_with_the_ball(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("The original game", 5)
    game = app.now.game
    app.spoken.clear()
    game.possession(0)
    app.now.show_events()
    run_for(app, 1)
    said = " ".join(app.spoken).lower()
    assert "your ball" in said
    assert not any(kind in said for kind in DEFENSES)
