student_age = 18
intermediate_percentage = 72
min_age = 17
min_percentage = 60
age1 = student_age >= min_age
percentage2 = intermediate_percentage >= min_percentage
is_eligible = age1 and percentage2
print("student_age:", student_age)
print("intermediate_perccentage:", intermediate_percentage)
print("min_age:", min_age)
print("age1:", age1)
print("percentage2:", percentage2)
print("is_eligible:", is_eligible)