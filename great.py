#customer bank account balance
customer = float(input("enter amount to withdraw:\n"))
balance = 10000
if customer >= 0 and customer <= balance:
    if customer % 1000 == 0:
        balance -= customer
        print("transection successful")
    else:
        print("invalide amount")

elif customer > balance:
        print("insufficient fund")
else:
        print("out of range")
        print(balance)

#tiket to the party
age_tiket = int(input("enter your age:\n"))
if age_tiket >= 18:
        print("you can buy tiket")
if age_tiket >=60:
        print("senior discount")
else:
    if age_tiket >= 12:
        print("teens")
    else:
        print("kids")
#budget of buying phone 
budget_phone = float(input("enter the budget of the phone to spend:\n"))
if budget_phone >= 500:
    if  budget_phone >= 1000:
        print("Google pixel 9pro")
    else:
        print("iphone")
else:
    if budget_phone >= 200:

        print("Redmi")
    else:
        print("save more")




