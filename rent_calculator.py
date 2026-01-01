# rent  calculatir in python
## we need from the user
# Total rent 
# Total food order for snacking
# Electricity units spendes
# Charge per unit
# Person living in room/flat
## output
# Total amount you've to pay is

rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of food orderd = "))
electricity_spends = int(input("Enter the total of electricity spends = "))
Charge_per_unit = int(input("Enter the charges per units = "))
person = int(input("Enter the number of person living in room/flat = "))

total_bill = electricity_spends * Charge_per_unit
output = (rent + food + total_bill) // person
print("Each person will be pay = ", output)