# 🐢 Turtle Race

A fun Python game built with Python's `turtle` graphics module where six colourful turtles race to the finish line. Before the race begins, the player places a bet on which turtle they think will win. The turtles move forward by random distances until one crosses the finish line.

## 🚀 Features

- 🐢 Six colourful racing turtles
  - 🔴 Red
  - 🟠 Orange
  - 🟡 Yellow
  - 🟢 Green
  - 🔵 Blue
  - 🟣 Purple
- 🎲 Random turtle movement makes every race unique.
- 🎯 Place a bet before the race starts.
- 🏁 Dashed finish line displayed on the screen.
- 🏆 Winning turtle is announced directly on the game window.
- 🖥️ Built using Python's built-in `turtle` graphics library.

## 🛠️ Requirements

- Python 3.x

No external libraries are required. The project only uses Python's standard library:

- `turtle`
- `random`

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/turtle-race.git
```

2. Navigate to the project folder:

```bash
cd turtle-race
```

3. Run the program:

```bash
python main.py
```

## 🎮 How to Play

1. A window opens displaying six turtles at the starting line.
2. Enter the colour of the turtle you think will win.
3. Watch the race as each turtle moves forward a random distance.
4. The first turtle to cross the finish line wins.
5. The result is displayed at the top of the game window.

## 📂 Project Structure

```
turtle-race/
│── main.py
└── README.md
```

## ⚙️ How It Works

1. Six turtles are created and positioned at the starting line.
2. A dashed finish line is drawn near the right side of the screen.
3. The player enters a colour as their bet.
4. During each iteration of the race:
   - Every turtle moves forward by a random distance between **0 and 10 pixels**.
5. The first turtle to cross the finish line wins.
6. The game compares the winning turtle's colour with the player's bet and displays either a winning or losing message on the screen.

## 🧠 Concepts Practised

This project demonstrates:

- Object-Oriented Programming (OOP)
- Python lists
- Loops (`for` and `while`)
- Conditional statements
- User input
- Random number generation
- Turtle graphics
- Working with multiple objects
- Screen drawing and positioning

## 🔮 Future Improvements

- Allow the player to choose the number of turtles (2–6).
- Add a scoreboard to track wins across multiple races.
- Play multiple races without restarting the application.
- Add a countdown before each race begins.
- Display each turtle's speed during the race.
- Record race times.
- Add sound effects and simple animations.
- Introduce a championship mode where the first turtle to win a set number of races is crowned the champion.

## 📜 Licence

This project is open source and available under the MIT License.

---

Built with ❤️ using Python and the Turtle graphics library.
