customer_bill = 4780
is_member = True
eligible_criteria = customer_bill >= 5000 or is_member
is_non_member = not is_member
print("customer_bill:", customer_bill)
print("is_member:", is_member)
print("eligible_criteria:", eligible_criteria)
print("is_non-member:", is_non_member)