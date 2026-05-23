import tkinter as tk
from tkinter import messagebox
import json
import os

# -------- FILE --------
DATA_FILE = "inventory.json"

products = []

BG = "#dfe6ee"
SCREEN_BG = "#f7f9fc"
PRIMARY = "#2c3e50"
ACCENT = "#3498db"
WHITE = "#ffffff"
DANGER = "#e74c3c"

# ---------------- SAVE / LOAD ----------------
def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(products, f)

def load_data():
    global products
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            products = json.load(f)

# ---------------- FUNCTIONS ----------------
def show_frame(frame):
    frame.tkraise()
    if frame == frames["list"]:
        update_display()

def add_product():
    name = entry_name.get().strip()
    price = entry_price.get().strip()
    qty = entry_qty.get().strip()

    if not name or not price or not qty:
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        price = float(price)
        qty = int(qty)
    except:
        messagebox.showerror("Error", "Invalid number input")
        return

    products.append({"name": name, "price": price, "qty": qty})
    save_data()

    messagebox.showinfo("Success", "Product Added!")

    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_qty.delete(0, tk.END)

def update_display():
    listbox.delete(0, tk.END)

    total_items = 0
    total_value = 0

    low_stock_count = 0
    low_stock_items = []

    for p in products:
        listbox.insert(
            tk.END,
            f"{p['name']} | ₱{p['price']:.2f} | Qty: {p['qty']}"
        )

        total_items += p['qty']
        total_value += p['price'] * p['qty']

        # 🔥 LOW STOCK CONDITION (BELOW 5)
        if p["qty"] < 5:
            low_stock_count += 1
            low_stock_items.append(p["name"])

    # ---- TOTALS ----
    lbl_total_items.config(text=str(total_items))
    lbl_total_value.config(text=f"₱{total_value:.2f}")
    lbl_grand_total.config(text=f"₱{total_value:.2f}")
    lbl_value_screen.config(text=f"₱{total_value:.2f}")

    # ---- LOW STOCK UPDATE ----
    lbl_low_count.config(text=str(low_stock_count))

    if low_stock_items:
        low_alert_label.config(
            text="Low stock: " + ", ".join(low_stock_items)
        )
    else:
        low_alert_label.config(text="No low stock items")
# ---------------- DELETE ----------------
def delete_product():
    name = update_name.get().strip()

    if not name:
        messagebox.showerror("Error", "Enter product name to delete")
        return

    for p in products:
        if p["name"].lower() == name.lower():
            products.remove(p)

            save_data()
            update_display()

            messagebox.showinfo("Deleted", "Product removed!")
            return

    messagebox.showerror("Error", "Product not found")
# ---------------- UPDATE ----------------
selected_index = None

def load_selected():
    global selected_index

    selected = listbox.curselection()

    if not selected:
        messagebox.showerror("Error", "Select a product first")
        return

    selected_index = selected[0]
    p = products[selected_index]

    update_name.delete(0, tk.END)
    update_price.delete(0, tk.END)
    update_qty.delete(0, tk.END)

    update_name.insert(0, p["name"])
    update_price.insert(0, str(p["price"]))
    update_qty.insert(0, str(p["qty"]))

    show_frame(frames["update"])

def update_product():
    name = update_name.get().strip()
    price = update_price.get().strip()
    qty = update_qty.get().strip()

    if not name or not price or not qty:
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        price = float(price)
        qty = int(qty)
    except:
        messagebox.showerror("Error", "Invalid number input")
        return

    # 🔥 SEARCH PRODUCT BY NAME
    for p in products:
        if p["name"].lower() == name.lower():
            p["price"] = price
            p["qty"] = qty

            save_data()
            update_display()

            messagebox.showinfo("Success", "Product Updated!")
            return

    messagebox.showerror("Error", "Product not found")

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Inventory App")
root.geometry("420x700")
root.configure(bg=BG)

phone = tk.Frame(root, bg=SCREEN_BG, width=360, height=650, bd=2, relief="ridge")
phone.place(relx=0.5, rely=0.5, anchor="center")

container = tk.Frame(phone, bg=SCREEN_BG)
container.place(relwidth=1, relheight=1)

# ---------------- FRAMES ----------------
frames = {}
for name in ["home", "add", "list", "overview", "update", "value"]:
    f = tk.Frame(container, bg=SCREEN_BG)
    f.place(relwidth=1, relheight=1)
    frames[name] = f

# ---------------- HOME ----------------
home = frames["home"]

tk.Label(home, text="INVENTORY APP",
         font=("Arial", 18, "bold"),
         bg=SCREEN_BG, fg=PRIMARY).pack(pady=20)

menu_frame = tk.Frame(home, bg=SCREEN_BG)
menu_frame.pack(pady=40)

def menu_btn(text, frame):
    return tk.Button(menu_frame, text=text,
                     width=22, height=2,
                     bg=ACCENT, fg=WHITE,
                     bd=0,
                     command=lambda: show_frame(frame))

menu_btn("Add Product", frames["add"]).pack(pady=8)
menu_btn("Inventory List", frames["list"]).pack(pady=8)
menu_btn("Overview", frames["overview"]).pack(pady=8)
menu_btn("Update Product", frames["update"]).pack(pady=8)
menu_btn("Total Value", frames["value"]).pack(pady=8)

# ---------------- ADD ----------------
add = frames["add"]

tk.Label(add, text="Add Product",
         font=("Arial", 18, "bold"),
         bg=SCREEN_BG, fg=PRIMARY).pack(pady=15)

form = tk.Frame(add, bg=WHITE, padx=15, pady=20)
form.pack(pady=10)

entry_name = tk.Entry(form, width=28)
entry_price = tk.Entry(form, width=28)
entry_qty = tk.Entry(form, width=28)

tk.Label(form, text="Product Name:", bg=WHITE).pack()
entry_name.pack()

tk.Label(form, text="Price:", bg=WHITE).pack()
entry_price.pack()

tk.Label(form, text="Quantity:", bg=WHITE).pack()
entry_qty.pack()

tk.Button(add, text="SAVE", bg=ACCENT, fg=WHITE,
          command=add_product).pack(pady=10)

tk.Button(add, text="BACK", bg=DANGER, fg=WHITE,
          command=lambda: show_frame(home)).pack()

# ---------------- LIST ----------------
list_frame = frames["list"]

tk.Label(list_frame, text="Inventory List",
         font=("Arial", 18, "bold"),
         bg=SCREEN_BG, fg=PRIMARY).pack(pady=10)

listbox = tk.Listbox(list_frame, width=40, height=18)
listbox.pack(pady=10)

tk.Button(list_frame, text="DELETE", bg=DANGER, fg=WHITE,
          command=delete_product).pack(pady=5)

tk.Button(list_frame, text="LOAD TO UPDATE", bg=ACCENT, fg=WHITE,
          command=load_selected).pack(pady=5)

tk.Button(list_frame, text="BACK", bg=DANGER, fg=WHITE,
          command=lambda: show_frame(home)).pack()

# ---------------- UPDATE ----------------
update = frames["update"]

tk.Label(update, text="Update Product",
         font=("Arial", 18, "bold"),
         bg=SCREEN_BG, fg=PRIMARY).pack(pady=15)

update_name = tk.Entry(update)
update_price = tk.Entry(update)
update_qty = tk.Entry(update)

tk.Label(update, text="Name").pack()
update_name.pack()

tk.Label(update, text="Price").pack()
update_price.pack()

tk.Label(update, text="Qty").pack()
update_qty.pack()

tk.Button(update, text="UPDATE", bg=ACCENT, fg=WHITE,
          command=update_product).pack(pady=10)

tk.Button(update, text="BACK", bg=DANGER, fg=WHITE,
          command=lambda: show_frame(home)).pack()

# ---------------- OVERVIEW ----------------
overview = frames["overview"]

tk.Label(overview, text="Inventory Overview",
         font=("Arial", 18, "bold"),
         bg=SCREEN_BG, fg=PRIMARY).pack(pady=10)

top_frame = tk.Frame(overview, bg=SCREEN_BG)
top_frame.pack(pady=5)

card1 = tk.Frame(top_frame, bg=WHITE, padx=15, pady=15)
card1.grid(row=0, column=0, padx=10)

tk.Label(card1, text="Total Products", bg=WHITE).pack()
lbl_total_items = tk.Label(card1, text="0",
                           font=("Arial", 16, "bold"),
                           bg=WHITE, fg=ACCENT)
lbl_total_items.pack()

card2 = tk.Frame(top_frame, bg=WHITE, padx=15, pady=15)
card2.grid(row=0, column=1, padx=10)

tk.Label(card2, text="Low Stock Items", bg=WHITE).pack()
lbl_low_count = tk.Label(card2, text="0",
                         font=("Arial", 16, "bold"),
                         bg=WHITE, fg=DANGER)
lbl_low_count.pack()

mid_card = tk.Frame(overview, bg=WHITE, padx=20, pady=20)
mid_card.pack(pady=10, fill="x", padx=15)

tk.Label(mid_card, text="Total Inventory Value", bg=WHITE).pack()
lbl_total_value = tk.Label(mid_card, text="₱0.00",
                           font=("Arial", 18, "bold"),
                           bg=WHITE, fg=ACCENT)
lbl_total_value.pack()

alert_card = tk.Frame(overview, bg="#fff3cd", padx=10, pady=10)
alert_card.pack(pady=10, fill="x", padx=15)

tk.Label(alert_card, text="⚠ Low Stock Alert", bg="#fff3cd").pack()
low_alert_label = tk.Label(alert_card, text="No low stock items", bg="#fff3cd")
low_alert_label.pack()

bottom_card = tk.Frame(overview, bg=WHITE, padx=20, pady=20)
bottom_card.pack(pady=10, fill="x", padx=15)

tk.Label(bottom_card, text="Grand Total Value", bg=WHITE).pack()
lbl_grand_total = tk.Label(bottom_card, text="₱0.00",
                           font=("Arial", 18, "bold"),
                           bg=WHITE)
lbl_grand_total.pack()

tk.Button(overview, text="BACK", bg=DANGER, fg=WHITE,
          bd=0, width=20,
          command=lambda: show_frame(home)).pack(pady=10)

# ---------------- VALUE ----------------
value = frames["value"]

lbl_value_screen = tk.Label(value, text="₱0.00",
                            font=("Arial", 24, "bold"))
lbl_value_screen.pack(pady=50)

tk.Button(value, text="BACK", bg=DANGER, fg=WHITE,
          command=lambda: show_frame(home)).pack()

# ---------------- START ----------------
load_data()
show_frame(home)
root.mainloop()