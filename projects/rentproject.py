#inputs we need from the user
#total rent
#total food ordered for snacking
#electricity units spend
#charge per unit
#number of person in flat/hostel/room
#output
#total amount you've to pay is
rent = int(input("enter you hostel/flat rent = "))
food = int(input("enter the amount of food ordered = "))
elect_spend = int(input("total electricity bill = "))
charge_per_unit = int(input("Enter charge per unit = "))
persons = int(input("enter the number of person living in flat= "))
total_bill = elect_spend * charge_per_unit
output = (food + rent + total_bill) // persons
print("Each person will pay = ",output)
