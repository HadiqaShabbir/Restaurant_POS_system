# from tkinter import *
# window=  Tk()
# window.geometry("500x550")
# window.title("HadiqaS Calculator")
# icon= PhotoImage(file= 'flower.png')
# window.iconphoto(True, icon)
# window.mainloop()

# import tkinter as tk
# from math import sqrt, pow, log10, pi, e
#
# # Function to handle button clicks
# def click(event):
#     text = event.widget.cget("text")
#     if text == "=":
#         try:
#             result = eval(str(screen.get()))
#             screen.set(result)
#         except Exception:
#             screen.set("Error")
#     elif text == "C":
#         screen.set("")
#     elif text == "CE":
#         current_text = screen.get()
#         screen.set(current_text[:-1])
#     else:
#         screen.set(screen.get() + text)
#
# # Functions for scientific calculations
# def square():
#     try:
#         result = pow(float(screen.get()), 2)
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def reciprocal():
#     try:
#         result = 1 / float(screen.get())
#         screen.set(result)
#     except ZeroDivisionError:
#         screen.set("Error")
#     except ValueError:
#         screen.set("Error")
#
# def square_root():
#     try:
#         result = sqrt(float(screen.get()))
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def cube():
#     try:
#         result = pow(float(screen.get()), 3)
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def cube_root():
#     try:
#         result = float(screen.get()) ** (1 / 3)
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def log_base_10():
#     try:
#         result = log10(float(screen.get()))
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def add_pi():
#     screen.set(screen.get() + str(pi))
#
# def add_e():
#     screen.set(screen.get() + str(e))
#
# # Initialize the main Tkinter window
# root = tk.Tk()
# root.title("Scientific Calculator")
# root.geometry("400x550")
# root.resizable(False, False)
#
# # Display for the calculator
# screen = tk.StringVar()
# screen.set("")
# entry = tk.Entry(root, textvar=screen, font="Arial 20", justify="right", bd=0, relief="flat", bg="#D6EAF8", fg="black")
# entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)
#
# # Button frame
# button_frame = tk.Frame(root, bg="#D6EAF8")
# button_frame.pack()
#
# # Button layout
# buttons = [
#     ["%", "CE", "C", "π"],
#     ["1/x", "x²", "√x", "log10"],
#     ["x³", "∛x", "e", "÷"],
#     ["7", "8", "9", "×"],
#     ["4", "5", "6", "-"],
#     ["1", "2", "3", "+"],
#     ["±", "0", ".", "="]
# ]
#
# # Colors for buttons
# number_color = "#85C1E9"
# operator_color = "#5DADE2"
# function_color = "#AED6F1"
# equals_color = "#3498DB"
#
# # Add buttons to the frame
# for row in buttons:
#     button_row = tk.Frame(button_frame, bg="#D6EAF8")
#     button_row.pack(fill=tk.BOTH)
#     for btn_text in row:
#         btn = tk.Button(
#             button_row,
#             text=btn_text,
#             font="Arial 16",
#             bg=function_color if btn_text not in ["÷", "×", "-", "+", "="] + ["7", "8", "9", "4", "5", "6", "1", "2", "3", "0"] else (operator_color if btn_text in ["÷", "×", "-", "+"] else equals_color),
#             fg="white" if btn_text in ["÷", "×", "-", "+", "="] else "black",
#             height=2,
#             width=5,
#             bd=2,  # Set border width
#             highlightbackground="white",  # White border background
#             highlightcolor="white",  # Highlight border color
#             highlightthickness=2  # Thickness of the white border
#         )
#         btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
#
#         # Assign specific functions to buttons
#         if btn_text == "x²":
#             btn.config(command=square)
#         elif btn_text == "1/x":
#             btn.config(command=reciprocal)
#         elif btn_text == "√x":
#             btn.config(command=square_root)
#         elif btn_text == "x³":
#             btn.config(command=cube)
#         elif btn_text == "∛x":
#             btn.config(command=cube_root)
#         elif btn_text == "log10":
#             btn.config(command=log_base_10)
#         elif btn_text == "π":
#             btn.config(command=add_pi)
#         elif btn_text == "e":
#             btn.config(command=add_e)
#         else:
#             btn.bind("<Button-1>", click)
#
# # Run the application
# root.mainloop()

#
# import tkinter as tk
# from math import sqrt, pow, log10, pi, e
#
# # Function to handle button clicks
# def click(event):
#     text = event.widget.cget("text")
#     if text == "=":
#         try:
#             result = eval(str(screen.get()))
#             screen.set(result)
#         except Exception:
#             screen.set("Error")
#     elif text == "C":
#         screen.set("")
#     elif text == "CE":
#         current_text = screen.get()
#         screen.set(current_text[:-1])
#     else:
#         screen.set(screen.get() + text)
#
# # Functions for scientific calculations
# def square():
#     try:
#         result = pow(float(screen.get()), 2)
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def reciprocal():
#     try:
#         result = 1 / float(screen.get())
#         screen.set(result)
#     except ZeroDivisionError:
#         screen.set("Error")
#     except ValueError:
#         screen.set("Error")
#
# def square_root():
#     try:
#         result = sqrt(float(screen.get()))
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def cube():
#     try:
#         result = pow(float(screen.get()), 3)
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def cube_root():
#     try:
#         result = float(screen.get()) ** (1 / 3)
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def log_base_10():
#     try:
#         result = log10(float(screen.get()))
#         screen.set(result)
#     except ValueError:
#         screen.set("Error")
#
# def add_pi():
#     screen.set(screen.get() + str(pi))
#
# def add_e():
#     screen.set(screen.get() + str(e))
#
# # Initialize the main Tkinter window
# root = tk.Tk()
# root.title("Scientific Calculator")
# root.geometry("400x550")
# root.resizable(False, False)
#
# # Display for the calculator
# screen = tk.StringVar()
# screen.set("")
# entry = tk.Entry(root, textvar=screen, font="Arial 20", justify="right", bd=0, relief="flat", bg="#D6EAF8", fg="black")
# entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)
#
# # Button frame
# button_frame = tk.Frame(root, bg="#D6EAF8")
# button_frame.pack()
#
# # Button layout
# buttons = [
#     ["%", "CE", "C", "π"],
#     ["1/x", "x²", "√x", "log10"],
#     ["x³", "∛x", "e", "÷"],
#     ["7", "8", "9", "×"],
#     ["4", "5", "6", "-"],
#     ["1", "2", "3", "+"],
#     ["±", "0", ".", "="]
# ]
#
# # Colors for buttons
# number_color = "#85C1E9"
# operator_color = "#5DADE2"
# function_color = "#AED6F1"
# equals_color = "#3498DB"
#
# # Add buttons to the frame
# for row in buttons:
#     button_row = tk.Frame(button_frame, bg="#D6EAF8")
#     button_row.pack(fill=tk.BOTH)
#     for btn_text in row:
#         btn = tk.Button(
#             button_row,
#             text=btn_text,
#             font="Arial 16",
#             bg=function_color if btn_text not in ["÷", "×", "-", "+", "="] + ["7", "8", "9", "4", "5", "6", "1", "2", "3", "0"] else (operator_color if btn_text in ["÷", "×", "-", "+"] else equals_color),
#             fg="white" if btn_text in ["÷", "×", "-", "+", "="] else "black",
#             height=2,
#             width=5,
#             bd=2,  # Set border width
#             highlightbackground="white",  # White border background
#             highlightcolor="white",  # Highlight border color
#             highlightthickness=2  # Thickness of the white border
#         )
#         btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
#
#         # Assign specific functions to buttons
#         if btn_text == "x²":
#             btn.config(command=square)
#         elif btn_text == "1/x":
#             btn.config(command=reciprocal)
#         elif btn_text == "√x":
#             btn.config(command=square_root)
#         elif btn_text == "x³":
#             btn.config(command=cube)
#         elif btn_text == "∛x":
#             btn.config(command=cube_root)
#         elif btn_text == "log10":
#             btn.config(command=log_base_10)
#         elif btn_text == "π":
#             btn.config(command=add_pi)
#         elif btn_text == "e":
#             btn.config(command=add_e)
#         else:
#             btn.bind("<Button-1>", click)
#
# #setting icon for title bar
# icon= tk.PhotoImage(file='images (1).png')
# root.iconphoto(True, icon)
#
# # Run the application
# root.mainloop()
#

import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage


class BBQPOS:
    def __init__(self, root):
        self.root = root
        self.root.title("BBQ Blaze POS")
        self.root.geometry("800x600")
        self.root.resizable(False, False)  # Disable resizing

        # Set background color
        self.root.config(bg="#FFDE00")

        # Create a canvas for scrolling
        self.canvas = tk.Canvas(root, bg="#FFDE00")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Add a scrollbar
        self.scrollbar = tk.Scrollbar(root, orient="vertical", command=self.canvas.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill="y")

        # Configure canvas scrolling
        self.canvas.config(yscrollcommand=self.scrollbar.set)

        # Create a frame inside the canvas
        self.main_frame = tk.Frame(self.canvas, bg="#FFDE00")
        self.canvas.create_window((0, 0), window=self.main_frame, anchor="nw")

        self.main_frame.bind(
            "<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        # Items menu with price and image path
        self.items = {
            "Beef Ribs": {"price": 15.99, "img": "beef_rib.png"},
            "Chicken Wings": {"price": 10.99, "img": "chicken_wings.png"},
            "BBQ Sauce": {"price": 2.99, "img": "bbq_sauce.png"},
            "Fries": {"price": 3.99, "img": "fries.png"},
            "Coleslaw": {"price": 4.49, "img": "coles.png"},
            "Soda": {"price": 1.99, "img": "soda.png"},
            "Beer": {"price": 4.99, "img": "beer.png"}
        }
        self.cart = {}
        self.total = 0.00

        # Title (centered)
        self.title_label = tk.Label(self.main_frame, text="BBQ Blaze POS", font=("Arial", 24), bg="#FF5733", fg="white")
        self.title_label.pack(fill=tk.X, pady=20)

        # Menu Frame (centered)
        self.menu_frame = tk.Frame(self.main_frame, bg="#FFDE00")
        self.menu_frame.pack(pady=20, fill=tk.X, expand=True)

        self.menu_label = tk.Label(self.menu_frame, text="Menu", font=("Arial", 18), bg="#FFDE00")
        self.menu_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Menu Buttons with Images and Prices
        row = 1
        col = 0
        for item, details in self.items.items():
            # Load item image
            img = PhotoImage(file=details["img"])
            img = img.subsample(5, 5)  # Resize image

            button = tk.Button(self.menu_frame, text=f"{item} - ${details['price']:.2f}", font=("Arial", 14),
                               image=img, compound="top", bg="#FF5733", fg="white",
                               command=lambda item=item: self.add_to_cart(item))
            button.grid(row=row, column=col, padx=50, pady=10, sticky="ew")
            button.image = img  # Keep reference to image
            col += 1
            if col == 2:  # Move to the next row after 2 items
                col = 0
                row += 1

        # Cart Frame (centered)
        self.cart_frame = tk.Frame(self.main_frame, bg="#FFDE00")
        self.cart_frame.pack(pady=20, fill=tk.X, expand=True)

        self.cart_label = tk.Label(self.cart_frame, text="Cart", font=("Arial", 18), bg="#FFDE00")
        self.cart_label.grid(row=0, column=0, columnspan=2)

        # Cart List
        self.cart_listbox = tk.Listbox(self.cart_frame, width=40, height=10, font=("Arial", 12), bd=2)
        self.cart_listbox.grid(row=1, column=0, padx=10, pady=10)

        # Total and Checkout Button (centered)
        self.total_label = tk.Label(self.main_frame, text=f"Total: ${self.total:.2f}", font=("Arial", 18), bg="#FFDE00")
        self.total_label.pack(pady=10)

        self.checkout_button = tk.Button(self.main_frame, text="Checkout", font=("Arial", 14), bg="#5DADE2", fg="white",
                                         command=self.checkout)
        self.checkout_button.pack(pady=20)

    def add_to_cart(self, item):
        """ Add item to cart and update the total """
        if item in self.cart:
            self.cart[item] += 1
        else:
            self.cart[item] = 1

        self.update_cart()
        self.calculate_total()

    def update_cart(self):
        """ Update the listbox with the current cart items """
        self.cart_listbox.delete(0, tk.END)
        for item, quantity in self.cart.items():
            price = self.items[item]["price"] * quantity
            self.cart_listbox.insert(tk.END, f"{item} x{quantity} - ${price:.2f}")

    def calculate_total(self):
        """ Calculate total price of items in cart """
        self.total = sum(self.items[item]["price"] * quantity for item, quantity in self.cart.items())
        self.total_label.config(text=f"Total: ${self.total:.2f}")

    def checkout(self):
        """ Handle the checkout process """
        if self.total == 0:
            messagebox.showwarning("Empty Cart", "Your cart is empty. Please add items to checkout.")
        else:
            self.cart.clear()  # Empty the cart after checkout
            self.update_cart()
            self.calculate_total()
            messagebox.showinfo("Checkout", f"Thank you for your order! Total: ${self.total:.2f}")
            self.total = 0.00  # Reset total after checkout


if __name__ == "__main__":
    root = tk.Tk()
    app = BBQPOS(root)

    #setting icon for title bar
    icon= tk.PhotoImage(file='icon.png')
    root.iconphoto(True, icon)
    root.mainloop()

