# LED Basketball Advanced

Basketball with a team-mate. The original game plays like Mattel's Basketball
2 of 1979: passes, five defenders, three kinds of defense, fouls, free throws,
the 24-second clock and three-point shots. Blind and sighted players play the
same game by the same rules, and you can play it entirely by ear.

In the extended games your team-mate runs free on a bigger court. You pass,
call screens, time your shots, fight for rebounds and defend.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-basketball-advanced/releases/latest)
and run it. You do not need Python or an administrator password. The installer
is not signed, so Windows may warn about it. If there is no release yet, run
it from the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Mattel's Basketball 2 of 1979. The court has seven columns and
five rows, and the basket is over the middle of the top row. You have one
team-mate, and five defenders are against you.

Before each attack the other side chooses its defense: 1 is man to man, 2 is a
zone, and 3 is a press. The one with the ball is not told which.

One press of an arrow is one step. Press two arrows together for a diagonal
step, or use Home, End, Page Up and Page Down.

T passes straight or diagonally toward your team-mate. If he is on that line
the ball gets to him, and you go on with him. A defender on the way takes the
ball, but not one right beside you.

Space shoots. The ball can go in from 17 places. Your step has a second, high
note there. A defender on the way blocks the shot, and the first one at the
loose ball has it. Two quick bells mean that nobody is in the way: shoot!

Most places are worth 2 points. The two top corners, the two places at the
sides of row 2, and the middle of row 1 are worth 3.

A shot may be fouled, most often near the basket. Then Space throws a free
throw, one after a basket and two after a miss.

You have 24 seconds for a shot, and may stand only 3 seconds in the key, which
is the middle three columns from row 3 up. A second of this clock is shorter
than a real one. There are four quarters of 12 minutes, and overtime after a
tie.

For blind players: the defenders buzz one after the other from left to right.
A higher buzz is nearer the top than you. A bell is your team-mate, and when a
second note rings with it, a pass will get there.

| Key | What it does |
|---|---|
| Arrows | One step; two together for a diagonal |
| Home, End, Page Up and Page Down | One diagonal step |
| T | Pass |
| Space or Enter | Start, shoot, free throw |
| 1, 2 and 3 | Your defense: man to man, zone or press |
| S | Score |
| C | Time, and the 24 seconds |
| D | Where the defenders are |
| W | Where you are, and what a shot is worth |
| B | Where your team-mate is |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Players:** 1, against the computer; 2, taking turns. At first 1.
- **Speed:** high school; college; all-star; professional. At first high
  school. These are the four speeds of the original.

### The extended games

- **Full game:** four quarters, and overtime after a tie
- **First to 21:** no game clock

Options:

- **Players:** 1, against the computer; 2, taking turns. At first 1.
- **Computer players:** easy; regular; hard. At first regular.
- **Defenders:** 2 or 3. At first 2.
- **Quarter:** 30 seconds, 1 minute or 2 minutes. At first 1 minute.
- **Practice:** Shooting practice, Passing practice and Team play.

## How to play the extended games

In these games you play with a team-mate on half a court of nine columns and
seven rows. The basket is in the middle of the top row. Two or three defenders
are against you. Hold the arrows to run.

Your team-mate runs to a free place. A bell tells where: its height is the
row, and its side is left or right of you. When a second, high note rings with
it, the pass is open. T passes. Then you are the one who has the ball.

To shoot, hold Space. Notes rise. Let go at the note with a bell in it: it is
right for your distance. Two quick bells tell you that a shot from here has a
good chance. Each defender beside you makes it worse. From four steps or more
a basket is worth 3, or else 2.

A buzz is a defender: high when above you, low when below. Two quick buzzes
are right beside you. When you hear three rising chirps, the ball is about to
be stolen: step away or pass.

C calls a screen: your team-mate stands in the way of the nearest defender. Go
past him on that side.

After a miss the ball falls near the basket. Run to its bells: the first one
there has it. You have 24 seconds for a shot, and the last five tick.

When the computer has the ball you are a defender. The ball sounds from its
side, and bends up or down to its row. Twice means that you are beside it:
press Space to reach for it. Half of these work, and after a miss you are off
balance. Tab takes another defender.

Full game has four quarters, and overtime after a tie. In First to 21 there is
no game clock. The practice has shots from anywhere, passes until one is
stolen, and team play with screens.

Two players: the one with the ball has the arrows, Space and T. The other one
defends with W, A, S and D, reaches with F, and takes another defender with Q.

| Key | What it does |
|---|---|
| Arrows | Run. Hold them, and two together for a diagonal. |
| Space or Enter | Start. Hold it for a shot, and let go. On defense: reach for the ball. |
| T | Pass |
| C | Call a screen |
| Tab | The other team-mate. On defense: another defender. |
| W, A, S and D | Run on defense, for two players |
| F and Q | Reach for the ball, and another defender, for two players |
| S, or V for two players | Score and time |
| D | Where the defenders are |
| W, or L for two players | Where you and the ball are |
| B | Where your team-mates are, and who is open |
| G | Where the basket is, and the chance of a shot |

## Practice

Practice is in Options, when Game type is extended.

- **Shooting practice:** ten shots from anywhere
- **Passing practice:** pass until one is stolen, at most 20 times
- **Team play:** ten attacks, to try passes and screens

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | One step; two together for a diagonal. |
| Left stick, across a corner | The same, one step across the corner. |
| A | Start, shoot, free throw. |
| B | Pass. |
| X | Where you are, and what a shot is worth. |
| Y | Where the defenders are. |
| Left bumper | Where your team-mate is. |
| Right bumper | Time, and the 24 seconds. |
| Left trigger | Score. |
| Right stick, left and right | Choose a character. Press the stick to type it. Your defense: man to man, zone or press. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Run. Hold them, and two together for a diagonal. |
| Left stick | It goes in eight directions. |
| A | Start. Hold it for a shot, and let go. On defense: reach for the ball. |
| B | Pass. |
| X | The other team-mate. On defense: another defender. |
| Y | Where the defenders are. |
| Left bumper | Where your team-mates are, and who is open. |
| Right bumper | Where you and the ball are. |
| Left trigger | Call a screen. |
| Right trigger | Score and time. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Where the basket is, and the chance of a shot. |
| Second controller | With two people and two controllers, each has one side. The side that defends runs with the left stick or the directional pad. A reaches for the ball, and X changes the defender. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in this folder:

    %APPDATA%\LED Basketball Advanced

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game, and three
ticks count you in when you go on.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBasketballAdvancedSetup-<version>.exe` with Inno Setup 6. If
Inno Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the original: five defenders, three defenses, fouls and clocks
- `game.py`: the new games: the meter, rebounds, quarters and drills
- `handheld.py`: keys, words and sounds of the original
- `team.py`: team-mates, passes, steals and computer players of the new games
- `teamplay.py`: keys, words and sounds that go with team.py
- `plays.py`: what is special about basketball there
- `fieldsounds.py`: sounds that games with teams share
- `fields.py`: held arrows, sides and the round of guiding sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Basketball Advanced is open source under the [MIT License](LICENSE). It is
by Ken Perry and builds on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
