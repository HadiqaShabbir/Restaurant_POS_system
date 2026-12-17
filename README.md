# BBQ Blaze POS

A point-of-sale desktop app for a BBQ restaurant, built with Python, Tkinter and SQLite.
I first made it in my first year of university and later improved the UI and features.

![Screenshot](screenshot.png)

## Features
- Menu cards with images, category tabs and search
- Order editing: change quantity, remove item, clear order
- Discounts and tax
- Cash, card and online payment options (recorded only, no real payment processing)
- Change calculation and saved text receipts
- Sales history, daily summary and CSV export

## Data
Sales are saved in `pos_sales.db` (SQLite) and receipts in `receipts/`, both next to `main.py`.
Both are created automatically and ignored by Git.

## Run
    python main.py

Python 3.8+ is required. Optional, for better image scaling: `pip install pillow`.
On Linux you may need `sudo apt install python3-tk`.

## Shortcuts
| Key | Action |
|---|---|
| Ctrl+F | Search the menu |
| Esc | Clear search / close a popup |
| F12 | Take payment |
| + / - / Delete | Edit the selected order line (click it first) |

## Tests
    python -m unittest
