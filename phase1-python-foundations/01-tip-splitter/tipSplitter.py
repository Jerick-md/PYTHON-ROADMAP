#Project: 01 - TIP SPLITTER
#When you dont know the equation behind the problem, just look or search for it on the internet. For example, if you want to calculate the tip amount per person, you can search for "tip calculator" or "tip calculator formula" and you will find the equation to calculate the tip amount per person.

#Equation to calculate the tip amount per person
# tip_per_person = tip / num_people

bill = float(input("Enter the bill amount: "))
tip = float(input('Enter the tip amount: '))
num_people = int(input("Enter the number of people: "))

tipAmount = bill * (tip / 100)
totalBill = bill + tipAmount
amount_per_person = totalBill / num_people

print(f"Tip amount per person: ${tipAmount:.2f}")
print(f"Total bill amount: ${totalBill:.2f}")
print(f"Amount per person: ${amount_per_person:.2f}")