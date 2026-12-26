price = int(input("enter numbers"))
quantity = int(input("enter numbers"))
print("total:", price * quantity)
total = price * quantity

if total > 100: 
    print("too expensive")
else:
    print("OK")