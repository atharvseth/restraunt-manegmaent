import tkinter as Tk
from tkinter import ttk , messagebox 

class RestrauntOrderWanagement :
    def __init__(self, root):
        self.root  = root
        self.root.title("RESTRAUNT MANAGEMENT APP")

        self.menu_items = {
            "FRENCH FRIES": 2,
            "VEG-LUNCH COMBOS": 2.5,
            "NON-VEG LUNCH COMBOS": 3 ,
            "VEG BURGER ": 2,
            "NON-VEG BURGER": 2.5,
            "CHEESY VEG-BERGER":3,
            "CHEESY NON-VEG BERGER":3.5,
            "VEG-PIZZA":3,
            "NON-VEG PIZZA":3.5,
            "CHEESY VEG- PIZZA" :4,
            "CHEESY NON-VEG-PIZZA":4.5,
            "COLD DRINGS":1
        }

        self.exchange_rate = 82
        self.setup_background(root)

        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5,anchor=Tk.CENTER)

        ttk.Label(
            frame,
            text = "RESTRAUNT HOTEL MANAGEMENT",
            font = ("Arial" , 20, "bold")
        ).grid(row=0,columnspan=3, padx= 10, pady= 10)

        self.menu_labels = {}
        self.menu_quantities = {}

        for i , (items, price) in enumerate(self.menu_items(), start=1):
            label = ttk.label(
                frame,
                text = f"{items} (₹{price}):",
                font=("Arial", 12)
            )
            label.grid(row=i, colmn=0, padx=10,pady=5)
            self.menu_labels[items]= label

            quantity_entry = ttk.Entry(frame, widths = 5)
            quantity_entry.grid(row=i, column=1 , padx=10,pady=5)
            self.menu_quantities[items] = quantity_entry

            self.currency_var = Tk.StringVar()
            ttk.label(
                frame,
                text = "currency",
                font = ("Arial", 12)
            ).grid(
                row = len(self.menu_items) + 1,
                column= 0,
                padx=10,
                pady=5
            )

            # Button to place the order

            order_button = ttk.Button(

            frame,

            text="Place Order",

            command=self.place_order

            )

            order_button.grid(

            row=len(self.menu_items) + 2,

            columnspan=3,

            padx=10,

            pady=10

            )

    def place_order(self):

        total_cost = 0

        order_summary = "Order Summary:\n"

        currency = self.currency_var.get()

        symbol = "₹" if currency == "INR" else "$"

        rate = self.exchange_rate if currency == "INR" else 1

        for item, entry in self.menu_quantities.items():

            quantity = entry.get()

            if quantity.isdigit():

                quantity = int(quantity)

                price = self.menu_items[item] * rate

                cost = quantity * price

                total_cost += cost

                if quantity > 0:

                    order_summary += (

                    f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n"

                )

        if total_cost > 0:

            order_summary += f"\nTotal Cost: {symbol}{total_cost}"

            messagebox.showinfo("Order Placed", order_summary)

        else:

            messagebox.showerror("Error", "Please order at least one item.")

if __name__ == "__main__":

    root = Tk.Tk()

    app = RestaurantOrderManagement(root)

    root.geometry("800x600") # Set the size of the window

    root.mainloop() # Start the GUI loop
