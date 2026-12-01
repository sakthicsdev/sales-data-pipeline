sales = [1200, 300, 4500, 800, 2500]
for amt in sales:
    if amt > 1000:
        print(amt)

order = {
    'product' : "Phone", 
    'region' : "Coimbatore", 
    'price' : 15000, 
    'quantity' : 3
    }
order["total"] = order['price'] * order['quantity']

print(order)

def is_valid_sale(amt):
    if amt > 0:
        return True
    else:
        return False

for amt in sales:
    print(amt,is_valid_sale(amt))