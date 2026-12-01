def calculate_total(price, quantity):
    total = price * quantity
    return total

laptop_total = calculate_total(45000, 2)
mouse_total = calculate_total(500, 3)
print("Laptop total:", laptop_total)
print("Mouse total:", mouse_total)