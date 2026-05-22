# Tic-Tac-Toe (X and O)

Two-player tic-tac-toe — play in the browser or in the terminal.

## Web (recommended)

From the project folder, start a local server:

```bash
python -m http.server 8080
```

Then open in your browser: **http://localhost:8080**

On Windows you can also double-click `index.html`, or run:

```bash
start index.html
```

### Web features

- Click cells to place X or O
- Live scoreboard and turn highlight
- Winning cells glow
- **New round** and **Reset scores** buttons

## Terminal

```bash
python tic_tac_toe.py
```

On Windows, if `python` is not found:

```bash
py tic_tac_toe.py
```

1. Player X goes first, then Player O.
2. Enter a number **1–9** to place your mark.
3. First player to get three in a row wins.
4. Type `y` after a game to play again.

## Docker

Build and run the web game in a container:

```bash
docker build -t tic-tac-toe .
docker run -d -p 8080:80 --name tic-tac-toe tic-tac-toe
```

Open **http://localhost:8080** in your browser.

Stop and remove the container:

```bash
docker stop tic-tac-toe
docker rm tic-tac-toe
```
