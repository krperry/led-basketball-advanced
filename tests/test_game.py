"""The new games: team-mates, passes, steals, the meter and rebounds."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from fields import PEOPLE, TWO
from game import HOOP, SHOT_CLOCK, TARGET, HalfCourt
from team import LIVE, LOOSE, METER, OVER, PASS, READY, SHOT, far, path


def live(kind="game", at=(4, 1), mate=(7, 3), defense=(), **how):
    game = HalfCourt(kind, **how)
    game.robots, robots = (), game.robots
    game.start()
    game.robots = robots
    game.attack = [at, mate]
    game.defense = list(defense)
    game.waits, game.reach = [99] * len(defense), [0] * len(defense)
    game.mate_wait = 99
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_paths_have_no_gaps():
    for b in [(x, y) for x in range(9) for y in range(7)]:
        spots = [(4, 3), *path((4, 3), b), b]
        assert all(far(p, q) <= 1 for p, q in zip(spots, spots[1:]))


def test_a_pass_changes_the_one_you_are():
    game = live()
    game.throw()
    assert game.state == PASS
    game.update(1)
    assert game.state == LIVE and game.at == (7, 3) and game.holder == 1


def test_a_defender_on_the_way_takes_the_pass():
    game = live(at=(1, 1), mate=(7, 1), defense=[(4, 1)])
    assert not game.lane_open(1)
    game.throw()
    game.update(1)
    assert game.team == 1 and ("turnover", "intercepted") in game.events


def test_a_steal_comes_after_a_warning():
    game = live(defense=[(4, 2)], level=2, robots=(1,))
    game.waits = [0]
    game.tick()
    assert "reach" in kinds(game)
    game.attack[0] = 1, 1                # away in time
    game.update(1)
    assert game.team == 0
    game = live(defense=[(4, 2)], robots=(1,))
    game.rng.random = lambda: 0.0
    game.waits = [0]
    game.update(1)
    assert game.team == 1


def test_the_right_light_makes_the_shot():
    game = live(at=(4, 4))
    right = game.right_light()
    chances = [game.chance(light) for light in range(1, 11)]
    assert max(chances) == chances[right - 1] == game.chance(right)
    guarded = live(at=(4, 4), defense=[(4, 5), (3, 4)])
    assert guarded.chance(right) < game.chance(right) / 2


@pytest.mark.parametrize("at, points", [((4, 3), 2), ((4, 2), 3),
                                        ((0, 6), 3), ((1, 6), 2)])
def test_two_and_three_points(at, points):
    game = live(at=at)
    game.rng.random = lambda: 0.0
    game.press_shot()
    assert game.state == METER
    game.release()
    assert game.state == SHOT
    game.update(1.5)
    assert game.scores == [points, 0] and game.team == 1


def test_the_meter_lets_go_by_itself():
    game = live()
    game.press_shot()
    game.update(1.1)
    assert game.state == SHOT


def test_a_rebound_goes_to_the_first_one():
    game = live(at=(4, 4))
    game.set_loose((4, 5), 0.2)
    game.update(0.3)
    assert game.state == LIVE and "rebound" in kinds(game)
    game = live(at=(0, 0), mate=(8, 0), defense=[(4, 5)])
    game.set_loose((4, 5), 0.2)
    game.update(0.3)
    assert game.team == 1


def test_the_shot_clock():
    game = live()
    game.update(SHOT_CLOCK + 0.1)
    assert ("turnover", "24 seconds") in game.events


def test_a_screen_stands_in_the_way():
    game = live(defense=[(4, 3)], mate=(8, 6))
    game.mate_wait = 0.01
    game.call_screen()
    for _ in range(6):
        game.mate_wait, game.screen = 0.01, 1
        game.tick()
    assert far(game.attack[1], (4, 3)) == 1


def test_a_shot_in_the_air_counts_after_the_buzzer():
    game = live(at=(4, 4))
    game.rng.random = lambda: 0.0
    game.clock = 0.05
    game.press_shot()
    game.release()
    game.update(1.5)
    assert game.scores == [2, 0] and game.quarter == 2


def test_first_to_21():
    game = live("race", at=(4, 5))
    game.scores = [TARGET - 1, 5]
    game.rng.random = lambda: 0.0
    game.press_shot()
    game.release()
    game.update(1.5)
    assert game.state == OVER


def test_a_person_defends_and_reaches():
    game = HalfCourt(robots=(1,))
    game.set_up(1)
    game.start()
    game.robot_wait = 99
    game.defense = [(4, 3), (0, 6)]
    game.waits = [0, 99]
    game.you = 0
    game.hold(0, (0, -1))
    assert game.defense[0] == (4, 2)
    game.rng.random = lambda: 0.0
    game.try_steal(0)
    assert game.team == 0
    game = HalfCourt(robots=(1,))
    game.set_up(1)
    game.start()
    before = game.you
    game.switch()
    assert game.you != before


@pytest.mark.parametrize("kind", ["game", "race", "shooting", "passing",
                                  "screens"])
def test_whole_games_end(kind):
    game = HalfCourt(kind, 30, 3, 1, (0, 1), 2)
    while game.state != OVER:
        game.update(5)
        assert game.ticks < 400_000


def test_a_player_who_only_listens_shoots_well(tmp_path):
    """The bot holds Space, and lets go at the note with the bell."""
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("Shooting practice", 4)
    game = app.now.game
    while game.state != OVER:
        if game.state == READY:
            app.key(pygame.K_SPACE)
            app.key_up(pygame.K_SPACE)
        app.played.clear()
        app.key(pygame.K_SPACE)
        for _ in range(150):
            run_for(app, 0.01)
            if any(e[3] for e in heard(app, "meter")):
                break
        app.key_up(pygame.K_SPACE)
        assert game.result[1] == 0       # the right light each time
        run_for(app, 2)
    assert game.good >= 5


def test_two_players_share_the_keys(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option(PEOPLE, TWO)
    app.start_play("Full game", 4)
    app.key(pygame.K_SPACE)
    game = app.now.game
    game.waits = [99, 99]
    at, guard = game.at, game.defense[game.you]
    app.key(pygame.K_LEFT)
    app.key(pygame.K_w)
    run_for(app, 0.1)
    assert game.at == (at[0] - 1, at[1])
    assert game.defense[game.you] == (guard[0], guard[1] + 1)


def test_computer_defenders_stay_on_the_court():
    game = HalfCourt(defenders=3, robots=(0, 1), seed=9)
    for _ in range(300):
        game.update(0.2)
        assert all(game.inside(p) for p in (*game.attack, *game.defense))
        assert game.state != LOOSE or game.inside(game.ball)
        assert HOOP == (4, 6)
