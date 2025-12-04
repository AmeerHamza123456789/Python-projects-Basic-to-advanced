##Input we need from the user
# total rent
# total food ordered for snaking
# electicity units 
# charge per uint
#person living in room/flat

##Output 
#Total amount yoy have to pay

rent=int(input("Enter your hostel/flat rent="))
food=int(input("Enter the amount of food ordered="))
electricity_spent=int(input("Enter the total amount of electricity spend="))
charge_per_unit=int(input("Enter the charge per unit="))
persons=int(input("Enter the number of person living in room/flat="))

totalbill=electricity_spent * charge_per_unit

output=(food+rent+totalbill)//persons

print("Each person will pay =",output)



