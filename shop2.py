price = int(input("Enter number"))
quantity = int(input("Enter number"))
total = price * quantity
print ("total", price * quantity)

if total > 100:
    print("too expensive")
else:
    print("OK")