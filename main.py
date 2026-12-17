"""BBQ Blaze POS - a small point-of-sale system built with Tkinter and SQLite.

Run:  python main.py
Optional (sharper, evenly sized images):  pip install pillow
"""

import csv
import sqlite3
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

try:
    from PIL import Image, ImageOps, ImageTk
except ImportError:  # Pillow is optional
    Image = None


# ---------------------------------------------------------------- Settings
APP_NAME = "BBQ Blaze POS"
APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "pos_sales.db"
RECEIPT_DIR = APP_DIR / "receipts"
TAX_PERCENT = 8
THUMB_SIZE = (150, 105)
CARD_WIDTH = 190

# name: (price in cents, category, image file, description)
# Money is stored as whole cents to avoid floating point rounding errors.
MENU = {
    "Beef Ribs": (1599, "Mains", "images/beef_rib.png",
        "Slow-smoked, glazed ribs"),
    "Chicken Wings": (1099, "Mains", "images/chicken_wings.png",
        "Smoky wings, BBQ glaze"),
    "Beef Brisket": (1699, "Mains", "images/brisket.png",
        "Smoked 12 hours, sliced"),
    "Pulled Pork Sandwich": (999, "Mains", "images/pulled_pork_sandwich.png",
        "Shredded pork on a bun"),
    "BBQ Burger": (1149, "Mains", "images/bbq_burger.png",
        "Beef, cheddar, BBQ sauce"),
    "Smoked Sausage": (899, "Mains", "images/smoked_sausage.png",
        "Three grilled links"),
    "Ribeye Steak": (1899, "Mains", "images/ribeye_steak.png",
        "Grilled, herb butter"),
    "Half Chicken": (1299, "Mains", "images/smoked_half_chicken.png",
        "Wood-smoked, juicy"),
    "Fries": (399, "Sides", "images/fries.png",
        "Crispy and salted"),
    "Coleslaw": (449, "Sides", "images/coles.png",
        "Creamy cabbage slaw"),
    "Mac and Cheese": (549, "Sides", "images/mac_and_cheese.png",
        "Cheesy baked pasta"),
    "Corn on the Cob": (349, "Sides", "images/corn_on_the_cob.png",
        "Buttered and grilled"),
    "Baked Beans": (379, "Sides", "images/baked_beans.png",
        "Sweet and smoky"),
    "Onion Rings": (449, "Sides", "images/onion_rings.png",
        "Golden battered rings"),
    "Garlic Bread": (329, "Sides", "images/garlic_bread.png",
        "Toasted, herb butter"),
    "BBQ Sauce": (299, "Sauces", "images/bbq_sauce.png",
        "House smoky sauce"),
    "Ranch Dip": (149, "Sauces", "images/ranch_dip.png",
        "Cool herb dip"),
    "Hot Sauce": (129, "Sauces", "images/hot_sauce.png",
        "Fiery chili kick"),
    "Soda": (199, "Drinks", "images/soda.png",
        "Chilled soft drink"),
    "Beer": (499, "Drinks", "images/beer.png",
        "Cold lager, 21+ only"),
    "Cola": (229, "Drinks", "images/cola.png",
        "Served with ice"),
    "Lemonade": (299, "Drinks", "images/lemonade.png",
        "Freshly squeezed"),
    "Iced Tea": (279, "Drinks", "images/iced_tea.png",
        "Lemon iced tea"),
    "Mineral Water": (149, "Drinks", "images/mineral_water.png",
        "Still, 500 ml"),
    "Strawberry Shake": (499, "Desserts", "images/strawberry_shake.png",
        "Thick, with cream"),
    "Chocolate Brownie": (549, "Desserts", "images/chocolate_brownie.png",
        "With vanilla ice cream"),
    "Apple Pie": (479, "Desserts", "images/apple_pie.png",
        "Warm cinnamon slice"),
}

BG = "#FFF6E5"
CARD = "#FFFFFF"
DARK = "#2B1D16"
RED = "#C8371E"
RED_HOVER = "#A62C16"
YELLOW = "#FFC222"
GREEN = "#2E7D32"
GREEN_HOVER = "#1F5E23"
GREY = "#EDE3D1"
GREY_HOVER = "#DDD0B8"
MUTED = "#7A6A5F"
FONT = "Segoe UI"


def money(cents):
    return f"${cents / 100:,.2f}"


def percent_of(cents, percent):
    """Percentage of an amount in cents, rounding half up."""
    return int(cents * percent / 100 + 0.5)


# ---------------------------------------------------------------- Logic
class Cart:
    """The current order. Contains no UI code, so it is easy to test."""

    MAX_QTY = 99

    def __init__(self):
        self.items = {}
        self.discount_percent = 0

    def change(self, name, amount):
        qty = min(self.items.get(name, 0) + amount, self.MAX_QTY)
        if qty > 0:
            self.items[name] = qty
        else:
            self.items.pop(name, None)

    def remove(self, name):
        self.items.pop(name, None)

    def clear(self):
        self.items.clear()
        self.discount_percent = 0

    def totals(self):
        subtotal = sum(MENU[n][0] * q for n, q in self.items.items())
        discount = percent_of(subtotal, self.discount_percent)
        tax = percent_of(subtotal - discount, TAX_PERCENT)
        return {
            "subtotal": subtotal,
            "discount": discount,
            "tax": tax,
            "total": subtotal - discount + tax,
        }


class SalesDB:
    """Saves completed orders in a local SQLite file."""

    def __init__(self, path=DB_PATH):
        self.conn = sqlite3.connect(path)
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT, subtotal INTEGER, discount INTEGER,
                tax INTEGER, total INTEGER, method TEXT,
                paid INTEGER, change_due INTEGER);
            CREATE TABLE IF NOT EXISTS order_items (
                order_id INTEGER REFERENCES orders(id),
                name TEXT, qty INTEGER, price INTEGER);
        """)

    def save(self, cart, method, paid):
        t = cart.totals()
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self.conn:  # commits everything together, or nothing
            order_id = self.conn.execute(
                "INSERT INTO orders (created_at, subtotal, discount, tax, total,"
                " method, paid, change_due) VALUES (?,?,?,?,?,?,?,?)",
                (now, t["subtotal"], t["discount"], t["tax"], t["total"],
                 method, paid, paid - t["total"]),
            ).lastrowid
            self.conn.executemany(
                "INSERT INTO order_items VALUES (?,?,?,?)",
                [(order_id, n, q, MENU[n][0]) for n, q in cart.items.items()],
            )
        return order_id, now

    def orders(self):
        return self.conn.execute(
            "SELECT id, created_at, method, total FROM orders ORDER BY id DESC"
        ).fetchall()

    def today_summary(self):
        today = datetime.now().strftime("%Y-%m-%d")
        count, revenue = self.conn.execute(
            "SELECT COUNT(*), COALESCE(SUM(total), 0) FROM orders"
            " WHERE created_at LIKE ?", (today + "%",)).fetchone()
        best = self.conn.execute(
            "SELECT name, SUM(qty) FROM order_items JOIN orders ON id = order_id"
            " WHERE created_at LIKE ? GROUP BY name ORDER BY SUM(qty) DESC LIMIT 1",
            (today + "%",)).fetchone()
        return count, revenue, best

    def export_csv(self, path):
        rows = self.conn.execute(
            "SELECT o.id, o.created_at, o.method, i.name, i.qty, i.price, o.total"
            " FROM orders o JOIN order_items i ON i.order_id = o.id ORDER BY o.id")
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["order", "date", "payment", "item", "qty",
                             "unit_price", "order_total"])
            for oid, date, method, name, qty, price, total in rows:
                writer.writerow([oid, date, method, name, qty,
                                 f"{price / 100:.2f}", f"{total / 100:.2f}"])


def build_receipt(order_id, date, cart, method, paid):
    t = cart.totals()
    line = "-" * 36

    def row(label, value):
        return f"{label:<24}{value:>12}"

    lines = [APP_NAME.center(36), f"Order #{order_id:04d}".center(36),
             date.center(36), line]
    lines += [row(f"{q} x {n}", money(MENU[n][0] * q)) for n, q in cart.items.items()]
    lines += [line, row("Subtotal", money(t["subtotal"]))]
    if t["discount"]:
        lines.append(row(f"Discount ({cart.discount_percent}%)", "-" + money(t["discount"])))
    lines += [row(f"Tax ({TAX_PERCENT}%)", money(t["tax"])),
              row("TOTAL", money(t["total"])), line,
              row(f"Paid ({method})", money(paid)),
              row("Change", money(paid - t["total"])),
              line, "Thank you, come again!".center(36)]
    return "\n".join(lines)


# ---------------------------------------------------------------- UI helpers
class FlatButton(tk.Label):
    """A flat coloured button. tk.Button ignores colours on macOS."""

    def __init__(self, parent, text, command, bg=GREY, hover=GREY_HOVER,
                 fg=DARK, size=11, padx=12, pady=6):
        super().__init__(parent, text=text, bg=bg, fg=fg, cursor="hand2",
                         font=(FONT, size, "bold"), padx=padx, pady=pady,
                         takefocus=True, highlightthickness=2,
                         highlightbackground=parent["bg"], highlightcolor=DARK)
        self.command, self.normal, self.hover = command, bg, hover
        self.bind("<Enter>", lambda e: self.config(bg=self.hover))
        self.bind("<Leave>", lambda e: self.config(bg=self.normal))
        for event in ("<Button-1>", "<Return>", "<space>"):
            self.bind(event, self._press)

    def _press(self, event):
        self.command()
        return "break"  # stop Enter also triggering the window's shortcut

    def set_colors(self, bg, hover, fg):
        self.normal, self.hover = bg, hover
        self.config(bg=bg, fg=fg)


def load_image(filename):
    """Return a thumbnail, or None if the file is missing or unreadable."""
    path = APP_DIR / filename
    try:
        if Image:
            with Image.open(path) as img:
                return ImageTk.PhotoImage(ImageOps.fit(img.convert("RGBA"), THUMB_SIZE))
        img = tk.PhotoImage(file=path)
        factor = max(1, -(-img.width() // THUMB_SIZE[0]),
                     -(-img.height() // THUMB_SIZE[1]))
        return img.subsample(factor)
    except (OSError, tk.TclError):
        return None


# ---------------------------------------------------------------- Application
class BBQPOS:
    def __init__(self, root, db=None):
        self.root = root
        self.db = db or SalesDB()
        self.cart = Cart()
        self.category = "All"
        self.columns = 0

        root.title(APP_NAME)
        root.geometry("1100x700")
        root.minsize(980, 620)
        root.configure(bg=BG)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=30, font=(FONT, 11),
                        background=CARD, fieldbackground=CARD)
        style.configure("Treeview.Heading", font=(FONT, 10, "bold"))
        style.map("Treeview", background=[("selected", YELLOW)],
                  foreground=[("selected", DARK)])

        self.images = {n: load_image(d[2]) for n, d in MENU.items()}
        self._build_header()
        self._build_order_panel()  # packed first so it keeps its width
        self._build_menu_panel()
        self._bind_keys()
        self.refresh_cart()

    # ----- layout
    def _build_header(self):
        header = tk.Frame(self.root, bg=DARK, padx=16, pady=10)
        header.pack(fill="x")
        tk.Label(header, text="BBQ BLAZE", font=(FONT, 20, "bold"),
                 bg=DARK, fg=YELLOW).pack(side="left")
        tk.Label(header, text="  Point of Sale", font=(FONT, 12),
                 bg=DARK, fg="white").pack(side="left")
        for text, command in (("Export CSV", self.export_sales),
                              ("Sales history", self.show_history)):
            FlatButton(header, text, command).pack(side="right", padx=4)

    def _build_menu_panel(self):
        panel = tk.Frame(self.root, bg=BG, padx=12, pady=10)
        panel.pack(side="left", fill="both", expand=True)

        bar = tk.Frame(panel, bg=BG)
        bar.pack(fill="x", pady=(0, 8))
        self.tabs = {}
        for name in ["All"] + list(dict.fromkeys(d[1] for d in MENU.values())):
            tab = FlatButton(bar, name, lambda n=name: self.set_category(n))
            tab.pack(side="left", padx=(0, 4))
            self.tabs[name] = tab
        self.tabs["All"].set_colors(RED, RED_HOVER, "white")

        search_row = tk.Frame(panel, bg=BG)
        search_row.pack(fill="x", pady=(0, 8))
        tk.Label(search_row, text="Search", bg=BG, fg=MUTED,
                 font=(FONT, 10)).pack(side="left", padx=(0, 6))
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_row, textvariable=self.search_var,
                                      font=(FONT, 11))
        self.search_entry.pack(side="left", fill="x", expand=True)
        self.search_var.trace_add("write", lambda *a: self.show_cards())

        area = tk.Frame(panel, bg=BG)
        area.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(area, bg=BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(area, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.grid_frame = tk.Frame(self.canvas, bg=BG)
        window = self.canvas.create_window((0, 0), window=self.grid_frame, anchor="nw")
        self.grid_frame.bind("<Configure>", lambda e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))

        def resize(event):
            self.canvas.itemconfigure(window, width=event.width)
            columns = max(1, event.width // CARD_WIDTH)
            if columns != self.columns:
                self.columns = columns
                self.show_cards()

        self.canvas.bind("<Configure>", resize)
        self.canvas.bind("<Enter>", lambda e: self._set_wheel(True))
        self.canvas.bind("<Leave>", lambda e: self._set_wheel(False))

        self.cards = {name: self._make_card(name) for name in MENU}

    def _make_card(self, name):
        price = MENU[name][0]
        card = tk.Frame(self.grid_frame, bg=CARD, padx=8, pady=8, cursor="hand2",
                        highlightthickness=2, highlightbackground=GREY)
        if self.images[name]:
            picture = tk.Label(card, image=self.images[name], bg=CARD)
        else:  # placeholder keeps the layout tidy if an image is missing
            picture = tk.Frame(card, width=THUMB_SIZE[0], height=THUMB_SIZE[1], bg=GREY)
            picture.pack_propagate(False)
            tk.Label(picture, text=name[0], font=(FONT, 36, "bold"),
                     bg=GREY, fg=MUTED).pack(expand=True)
        picture.pack()
        title = tk.Label(card, text=name, font=(FONT, 11, "bold"), bg=CARD, fg=DARK)
        title.pack(pady=(6, 0))
        info = tk.Label(card, text=MENU[name][3], font=(FONT, 9), bg=CARD,
                        fg=MUTED, wraplength=THUMB_SIZE[0], height=2, anchor="n")
        info.pack()
        cost = tk.Label(card, text=money(price), font=(FONT, 11), bg=CARD, fg=RED)
        cost.pack()
        FlatButton(card, "+ Add", lambda: self.add(name), bg=RED, hover=RED_HOVER,
                   fg="white", size=10, pady=3).pack(fill="x", pady=(6, 0))

        for widget in (card, picture, title, info, cost, *picture.winfo_children()):
            widget.bind("<Button-1>", lambda e: self.add(name))
        card.bind("<Enter>", lambda e: card.config(highlightbackground=RED))
        card.bind("<Leave>", lambda e: card.config(highlightbackground=GREY))
        return card

    def _build_order_panel(self):
        panel = tk.Frame(self.root, bg=CARD, width=390, padx=14, pady=12)
        panel.pack(side="right", fill="y")
        panel.pack_propagate(False)

        tk.Label(panel, text="Current order", font=(FONT, 16, "bold"),
                 bg=CARD, fg=DARK).pack(anchor="w")

        # Bottom widgets are packed first so they never get cut off.
        self.pay_button = FlatButton(panel, "Charge", self.open_payment, bg=GREEN,
                                     hover=GREEN_HOVER, fg="white", size=15, pady=10)
        self.pay_button.pack(side="bottom", fill="x")

        summary = tk.Frame(panel, bg=CARD)
        summary.pack(side="bottom", fill="x", pady=8)
        summary.columnconfigure(1, weight=1)
        self.summary = {}
        rows = [("subtotal", "Subtotal"), ("discount", "Discount"),
                ("tax", f"Tax ({TAX_PERCENT}%)"), ("total", "Total")]
        for i, (key, text) in enumerate(rows):
            font = (FONT, 18, "bold") if key == "total" else (FONT, 11)
            tk.Label(summary, text=text, font=font, bg=CARD, fg=DARK).grid(
                row=i, column=0, sticky="w")
            self.summary[key] = tk.Label(summary, font=font, bg=CARD, fg=DARK)
            self.summary[key].grid(row=i, column=1, sticky="e")

        discount_row = tk.Frame(panel, bg=CARD)
        discount_row.pack(side="bottom", fill="x")
        tk.Label(discount_row, text="Discount %", bg=CARD, fg=MUTED,
                 font=(FONT, 10)).pack(side="left")
        self.discount_var = tk.StringVar(value="0")
        box = ttk.Combobox(discount_row, textvariable=self.discount_var, width=5,
                           values=("0", "5", "10", "15", "20"), state="readonly")
        box.pack(side="left", padx=8)
        box.bind("<<ComboboxSelected>>", lambda e: self.set_discount())

        controls = tk.Frame(panel, bg=CARD)
        controls.pack(side="bottom", fill="x", pady=8)
        for text, command in (("-", lambda: self.change_selected(-1)),
                              ("+", lambda: self.change_selected(1)),
                              ("Remove", self.remove_selected)):
            FlatButton(controls, text, command).pack(side="left", padx=(0, 6))
        FlatButton(controls, "Clear", self.clear_order).pack(side="right")

        self.tree = ttk.Treeview(panel, columns=("qty", "amount"), height=5,
                                 selectmode="browse")
        self.tree.heading("#0", text="Item", anchor="w")
        self.tree.heading("qty", text="Qty")
        self.tree.heading("amount", text="Amount", anchor="e")
        self.tree.column("#0", width=200)
        self.tree.column("qty", width=50, anchor="center")
        self.tree.column("amount", width=90, anchor="e")
        self.tree.pack(fill="both", expand=True, pady=(8, 0))

    def _bind_keys(self):
        self.root.bind("<Control-f>", lambda e: self.search_entry.focus_set())
        self.root.bind("<Escape>", lambda e: self.search_var.set(""))
        self.root.bind("<F12>", lambda e: self.open_payment())
        self.tree.bind("<Delete>", lambda e: self.remove_selected())
        for key in ("<plus>", "<KP_Add>"):
            self.tree.bind(key, lambda e: self.change_selected(1))
        for key in ("<minus>", "<KP_Subtract>"):
            self.tree.bind(key, lambda e: self.change_selected(-1))

    def _set_wheel(self, active):
        for event in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            if active:
                self.canvas.bind_all(event, self._scroll)
            else:
                self.canvas.unbind_all(event)

    def _scroll(self, event):
        if self.grid_frame.winfo_height() > self.canvas.winfo_height():
            up = event.num == 4 or event.delta > 0
            self.canvas.yview_scroll(-1 if up else 1, "units")

    # ----- menu actions
    def set_category(self, category):
        self.category = category
        for name, tab in self.tabs.items():
            if name == category:
                tab.set_colors(RED, RED_HOVER, "white")
            else:
                tab.set_colors(GREY, GREY_HOVER, DARK)
        self.show_cards()

    def show_cards(self):
        query = self.search_var.get().strip().lower()
        for card in self.cards.values():
            card.grid_forget()
        visible = [n for n, d in MENU.items()
                   if self.category in ("All", d[1]) and query in n.lower()]
        columns = self.columns or 3
        for i, name in enumerate(visible):
            self.cards[name].grid(row=i // columns, column=i % columns,
                                  padx=5, pady=5, sticky="nsew")
        self.canvas.yview_moveto(0)

    # ----- order actions
    def add(self, name):
        self.cart.change(name, 1)
        self.refresh_cart(select=name)

    def selected(self):
        selection = self.tree.selection()
        return selection[0] if selection else None

    def change_selected(self, amount):
        name = self.selected()
        if name:
            self.cart.change(name, amount)
            self.refresh_cart(select=name)

    def remove_selected(self):
        name = self.selected()
        if name:
            self.cart.remove(name)
            self.refresh_cart()

    def clear_order(self):
        if self.cart.items and messagebox.askyesno(
                "Clear order", "Remove all items from this order?"):
            self.reset_order()

    def reset_order(self):
        self.cart.clear()
        self.discount_var.set("0")
        self.refresh_cart()

    def set_discount(self):
        self.cart.discount_percent = int(self.discount_var.get())
        self.refresh_cart(select=self.selected())

    def refresh_cart(self, select=None):
        self.tree.delete(*self.tree.get_children())
        for name, qty in self.cart.items.items():
            self.tree.insert("", "end", iid=name, text=name,
                             values=(qty, money(MENU[name][0] * qty)))
        if select in self.cart.items:
            self.tree.selection_set(select)
            self.tree.focus(select)
            self.tree.see(select)

        totals = self.cart.totals()
        for key, label in self.summary.items():
            sign = "-" if key == "discount" and totals[key] else ""
            label.config(text=sign + money(totals[key]))
        self.pay_button.config(text=f"Charge {money(totals['total'])}  (F12)")

    # ----- payment
    def open_payment(self):
        if not self.cart.items:
            messagebox.showwarning("Empty order", "Add at least one item first.")
            return

        total = self.cart.totals()["total"]
        win = self._dialog("Payment", "340x300")
        tk.Label(win, text=f"Amount due: {money(total)}", bg=BG, fg=DARK,
                 font=(FONT, 16, "bold")).pack(pady=(16, 10))

        method = tk.StringVar(value="Cash")
        choices = tk.Frame(win, bg=BG)
        choices.pack()
        for name in ("Cash", "Card", "Online"):
            ttk.Radiobutton(choices, text=name, value=name,
                            variable=method).pack(side="left", padx=8)

        tk.Label(win, text="Cash received", bg=BG, fg=MUTED,
                 font=(FONT, 10)).pack(pady=(14, 2))
        cash = tk.StringVar()
        entry = ttk.Entry(win, textvariable=cash, justify="center", font=(FONT, 14))
        entry.pack()
        hint = tk.Label(win, bg=BG, font=(FONT, 11, "bold"))
        hint.pack(pady=6)

        def paid_cents():
            if method.get() != "Cash":
                return total
            try:
                return round(float(cash.get()) * 100)
            except (ValueError, OverflowError):
                return None

        def update(*_):
            entry.state(["!disabled"] if method.get() == "Cash" else ["disabled"])
            paid = paid_cents()
            if paid is None:
                hint.config(text="Enter the amount received", fg=MUTED)
            elif paid < total:
                hint.config(text=f"Short by {money(total - paid)}", fg=RED)
            else:
                hint.config(text=f"Change: {money(paid - total)}", fg=GREEN)

        def confirm():
            paid = paid_cents()
            if paid is None or paid < total:
                self.root.bell()
                return
            try:
                order_id, date = self.db.save(self.cart, method.get(), paid)
            except sqlite3.Error as error:
                messagebox.showerror("Not saved", f"Could not save the order:\n{error}",
                                     parent=win)
                return
            receipt = build_receipt(order_id, date, self.cart, method.get(), paid)
            win.destroy()
            self.reset_order()
            self.show_receipt(order_id, receipt)

        cash.trace_add("write", update)
        method.trace_add("write", update)
        FlatButton(win, "Confirm payment", confirm, bg=GREEN, hover=GREEN_HOVER,
                   fg="white", size=12).pack(pady=6)
        win.bind("<Return>", lambda e: confirm())
        update()
        entry.focus_set()

    def show_receipt(self, order_id, receipt):
        try:
            RECEIPT_DIR.mkdir(exist_ok=True)
            path = RECEIPT_DIR / f"order_{order_id:04d}.txt"
            path.write_text(receipt, encoding="utf-8")
            note = f"Saved to receipts/{path.name}"
        except OSError:
            note = "Order saved, but the receipt file could not be written."

        win = self._dialog("Receipt", "400x500")
        tk.Label(win, text=note, bg=BG, fg=MUTED, font=(FONT, 10)).pack(pady=8)
        FlatButton(win, "New order", win.destroy, bg=RED, hover=RED_HOVER,
                   fg="white").pack(side="bottom", pady=10)
        text = tk.Text(win, font=("Courier", 11), width=36, relief="flat",
                       padx=12, pady=10)
        text.insert("1.0", receipt)
        text.config(state="disabled")
        text.pack(fill="y", expand=True)

    # ----- reports
    def show_history(self):
        win = self._dialog("Sales history", "560x440")
        count, revenue, best = self.db.today_summary()
        summary = f"Today: {count} orders  |  {money(revenue)}"
        if best:
            summary += f"  |  Best seller: {best[0]} ({best[1]})"
        tk.Label(win, text=summary, bg=BG, fg=DARK,
                 font=(FONT, 11, "bold")).pack(pady=10)

        columns = ("order", "date", "method", "total")
        table = ttk.Treeview(win, columns=columns, show="headings")
        for column, width in zip(columns, (70, 210, 100, 100)):
            table.heading(column, text=column.title())
            table.column(column, width=width, anchor="center")
        for order_id, date, method, total in self.db.orders():
            table.insert("", "end", values=(f"#{order_id:04d}", date, method, money(total)))
        table.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def export_sales(self):
        if not self.db.orders():
            messagebox.showinfo("Export", "There are no sales to export yet.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".csv", initialfile="bbq_sales.csv",
            filetypes=[("CSV files", "*.csv")])
        if not path:
            return
        try:
            self.db.export_csv(path)
            messagebox.showinfo("Export", "Sales exported successfully.")
        except OSError as error:
            messagebox.showerror("Export failed", str(error))

    def _dialog(self, title, size):
        win = tk.Toplevel(self.root, bg=BG)
        win.title(title)
        x, y = self.root.winfo_rootx() + 300, self.root.winfo_rooty() + 80
        win.geometry(f"{size}+{x}+{y}")
        win.transient(self.root)
        win.bind("<Escape>", lambda e: win.destroy())
        win.wait_visibility()
        win.grab_set()  # block the main window while the dialog is open
        return win


def main():
    root = tk.Tk()
    for path in (APP_DIR / "images" / "icon.png", APP_DIR / "icon.png"):
        if path.exists():
            root.iconphoto(True, tk.PhotoImage(file=path))
            break
    BBQPOS(root)
    root.mainloop()


if __name__ == "__main__":
    main()