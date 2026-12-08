product_name1 = "watch"
product_name2 = "wallet"
product_name3 = "bag"
quantity1 = 3
quantity2 = 6
quantity3 = 4
price1 = 2000
price2 = 1500
price3 = 3500
bill = quantity1 * price1 + quantity2 * price2 + quantity3 * price3 
discount_eligible = bill >= 5000
discount = bill * 10 / 100
sub_total = bill - discount
delivery_fee = 200
total = sub_total + delivery_fee
print("product_name1:",product_name1)
print("product_name2:",product_name2)
print("product_name3:",product_name3)
print("quantity1:",quantity1)
print("quantity2:",quantity2)
print("quantity3:",quantity3)
print("price1:",price1)
print("price2:",price2)
print("price3:",price3)
print("bill:",bill)
print("discount_eligible:",discount_eligible)
print("discount:",discount)
print("sub_total:",sub_total)
print("delivery_fee:",delivery_fee)
print("total:",total)