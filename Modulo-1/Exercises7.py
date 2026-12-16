price = int(input("enter price : "))
percentage = int(input("enter percentage: "))

discount = price * percentage / 100
final_price = price - discount

print (f"the final price is{final_price}$") 