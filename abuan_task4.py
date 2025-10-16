# 1. Create variables for age and is_student
age = 70
is_student = True

# 2. Determine the discount based on the rules
base_price = 12
if age <= 12:
    discount = 3  # Child discount
elif age >= 65:
    discount = 4  # Senior discount
elif is_student:
    discount = 3  # Student discount
else:
    discount = 0  # No discount

# 3. Calculate the final price
final_price = base_price - discount

# Print the final price
print("The ticket price is: $" + str(final_price))
