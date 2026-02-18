print("Welcome to the Tip Calculator!")
bill = float(input("How much was the total bill ? Rs"))
tip = int(input("How much would u like to tip 10%, 12% or 15% ? "))
people = int(input("how many people to split the bill in ? "))

#all in different variables to change easily and to understand logic
tip_to_give = (tip/100)
bill_with_tip = bill + bill * tip_to_give
final_pay = bill_with_tip / people

# if all in one line
# pay = (bill*(tip/100) + bill) / people


rounded_bill = round(final_pay, 2)

print(f"Each person should pay: Rs{rounded_bill}")
