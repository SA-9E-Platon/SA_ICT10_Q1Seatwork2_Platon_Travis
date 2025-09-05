from pyscript import display

# ===============================
# Shop Info
# ===============================
shop_name = "Travis Keyboard Supply"
owner_name = "Travis"
year_since = 2025

# Items
keyboard_parts = ["Switches (set of 35)", "Keycap Set (PBT)", "Keyboard Kit (65%)"]
accessories = ["Lube Kit", "Deskmat"]

# Hours
business_hours = ("6:00 AM", "12:00 AM")

# Menu Prices
menu = {
    "Switches (set of 35)": 450.00,
    "Keycap Set (PBT)": 1500.00,
    "Keyboard Kit (65%)": 3500.00,
    "Lube Kit": 300.00,
    "Deskmat": 800.00
}

# ===============================
# Display Content
# ===============================
display(shop_name, target="storeName")
display(f"Owner: {owner_name}", target="storeOwner")
display(f"Since {year_since}", target="storeSince")

# Menu Title
display("Product Pricelist", target="menuTitle")

# Products
display(keyboard_parts[0], target="switch1")
display(f"₱{menu['Switches (set of 35)']:.2f}", target="price1")

display(keyboard_parts[1], target="switch2")
display(f"₱{menu['Keycap Set (PBT)']:.2f}", target="price2")

display(keyboard_parts[2], target="kit1")
display(f"₱{menu['Keyboard Kit (65%)']:.2f}", target="price3")

display(accessories[0], target="keycap1")
display(f"₱{menu['Lube Kit']:.2f}", target="price4")

display(accessories[1], target="cable1")
display(f"₱{menu['Deskmat']:.2f}", target="price5")

# ===============================
# Info Boxes (plain text only)
# ===============================
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="shopHours")
display("Delivery Available", target="orderOption")
