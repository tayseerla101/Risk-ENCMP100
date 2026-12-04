# RISK UoAlberta

https://github.com/tayseerla101/Risk-ENCMP100

A text and graphic-based version of the board game *Risk*, played on a map of the University of Alberta campus. Built in Python for ENCMP 100.

Players take turns in Spyder's console, and the campus map (drawn with matplotlib) updates to show who owns each territory and how many troops are there.

## Requirements

A default **Spyder 6** installation. It already comes with numpy and matplotlib, so there is nothing extra to install.

## How to run

1. Download or clone this repo, keeping `RISKUoAlberta.py` and `map.jpeg` in the same folder.
2. Open `RISKUoAlberta.py` in Spyder.
3. Press **F5** (or click **Run**).
4. Type your answers in the **IPython Console**. The campus map shows up in the **Plots** pane and redraws after each attack.

Pick **1** to read the rules or **2** to jump straight in.

> If you get a "No such file" error for `map.jpeg`, Spyder is running from a different folder. Go to **Run > Configuration per file** and choose "The directory of the file being executed".

## How the game works

- **Players:** 2 to 6. Each player gets 25 troops, minus 5 for every player beyond two.
- **Setup:** Players roll to decide who goes first, then take turns claiming the 27 empty territories one at a time. Leftover troops are then placed on territories you already own.
- **Each turn:**
  1. **Reinforce:** You get 1 troop for every 3 territories you own, plus a bonus for holding a whole colour zone (Red +3, Blue +4, Green +7).
  2. **Attack:** Attack a neighbouring territory from one with at least 2 troops. Dice are compared highest to highest, and the defender wins ties.
  3. **Move:** Move troops between your territories along a connected route.
  4. **Pass:** End your turn.
- **Winning:** A player with no troops left is eliminated. The last player standing wins.

Enter `0` during an attack or move to go back to the choice menu.

### Map pieces

| Piece    | Worth     |
|----------|-----------|
| Infantry | 1 troop   |
| Horse    | 5 troops  |
| Cannon   | 10 troops |

## Files

| File               | What it is                                                              |
|--------------------|-------------------------------------------------------------------------|
| `RISKUoAlberta.py` | The full game. Run this one.                                            |
| `map.jpeg`         | The campus map background.                                              |
| `risk_func.py`     | An earlier draft of the game classes (not used by the main script).     |
| `test.py`          | Plays through the opening automatically with scripted inputs, for testing. |
