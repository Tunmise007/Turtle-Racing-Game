# 🐢 Turtle Race

A fun Python game built using the `turtle` graphics module where six colourful turtles race to the finish line. Before the race starts, the player places a bet on which turtle they think will win. The turtles move forward by random distances until one crosses the finish line.

## 📸 Preview

Six turtles line up at the starting line, and the race begins once you've placed your bet!

## 🚀 Features

- Six racing turtles:
  - 🔴 Red
  - 🟠 Orange
  - 🟡 Yellow
  - 🟢 Green
  - 🔵 Blue
  - 🟣 Purple
- Random turtle movement for an unpredictable race.
- User betting system.
- Announces whether your bet won or lost.
- Built using Python's built-in `turtle` module.

## 🛠️ Requirements

- Python 3.x
- No external libraries required.

The project only uses Python's standard library:

- `turtle`
- `random`

## ▶️ How to Run

1. Clone this repository:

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

1. A window will open displaying six turtles.
2. Enter the colour of the turtle you think will win when prompted.
3. Watch the race!
4. Once a turtle reaches the finish line, the program will tell you whether your bet was correct.

## 📂 Project Structure

```
turtle-race/
│── main.py
└── README.md
```

## 📖 How It Works

- Six turtles are created and positioned at the starting line.
- Each turtle is assigned a unique colour.
- During each iteration of the race loop:
  - Every turtle moves forward by a random distance between **0 and 10 pixels**.
- The first turtle to cross the finish line wins.
- The player's bet is compared to the winning turtle's colour and the result is displayed.

## 🧠 Concepts Practised

This project demonstrates:

- Lists
- Loops (`for` and `while`)
- Conditional statements
- User input
- Random number generation
- Object-Oriented Programming (OOP)
- Working with the `turtle` graphics library

## 💡 Future Improvements

- Display the winner on the screen instead of the console.
- Allow users to race more than once without restarting.
- Add a finish line graphic.
- Display turtle speeds during the race.
- Add a scoreboard for multiple races.
- Let the user choose the number of turtles.

## 📜 Licence

This project is open source and available under the MIT License.

---

Made with 🐢 and Python.
