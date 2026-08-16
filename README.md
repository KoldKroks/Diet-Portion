# Diet-Portion (DietTime)

An app that keeps your diet in order. DietTime is a simple portion-tracking
app for a food-exchange style eating plan (milk, fat, fruit, vegetable,
starch, and meat portions). Instead of counting calories, you tap a
counter each time you eat a portion from a category, and the app tells you
how many portions you have left for the day against your target.

## Features

- Six preset portion categories (Milk, Fat, Fruit, Vegetable, Starch, Meat),
  each with a daily target and a list of example food options
- One-tap increment/decrement counters per category
- Live status per category: portions left, goal met, or over target
- "View Food Options" toggle showing example portion sizes for each category
- "Reset Day" button to zero out all counters
- Counts persist between sessions using device shared preferences
- Dark theme UI that adapts its layout width to the device screen

## Tech Stack

- [Python](https://www.python.org/)
- [Flet](https://flet.dev/) — a framework for building Flutter-based apps
  in pure Python (desktop, web, and mobile)

## Setup & Run

1. Make sure you have Python 3.9+ installed.
2. Install Flet:
   ```bash
   pip install flet
   ```
3. Run the app:
   ```bash
   python main.py
   ```

This launches DietTime as a native desktop window. Flet also supports
running the same code as a web app (`flet run --web main.py`) or packaging
it for mobile/desktop — see the [Flet documentation](https://flet.dev/docs/)
for details.

## Project Structure

```
.
├── main.py       # App entry point: UI, state, and persistence logic
└── README.md
```

## License

Released under the [MIT License](LICENSE).
