#input user data
name=input("enter students name:")
admission_number=input("enter admission number:")
student_class=input("enter class:")
amount_paid=float(input("enter termly fees"))
termly_fees=float(input("enter termly fees"))
amount_paid=float(input("enter amount paid"))
fee_balance=termly_fees-amount_paid
if fee_balance > 5000:
        meal_card = "No meal card allocated"
elif 2000 <= fee_balance <= 5000:
        meal_card = "One-week meal card"
elif fee_balance < 2000:
        meal_card = "One-month meal card"
else:
        meal_card = "Full-term meal card"
print("\n--- Student Fee Summary ---")
print(f"Name: {name}")
print(f"Admission Number: {admission_number}")
print(f"Class: {student_class}")
print(f"Fee Balance: {fee_balance:.2f}")
print(f"Meal Card Allocation: {meal_card}")

# Run the program



