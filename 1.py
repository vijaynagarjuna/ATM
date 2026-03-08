Insert = input("Insert your card 💳(yes/no): ")
if Insert == "yes":
    print("Select your requirements: ")
else:
    print("Insert your card: ")
Requirements = input("Pin Change / Check Balance / Withdraw: ")
pin = 1432
if Requirements == "pin change":
    pin_enter = 1432
    pin_enter = int(input("Enter your pin ⬜️⬜️⬜️⬜️: "))
    new_pin = int(input("Enter your new pin ⬜️⬜️⬜️⬜️"))
    print("DONE ✅")
elif Requirements == "check balance":
    pin_enter = 1432
    pin_enter = int(input("Enter your pin ⬜️⬜️⬜️⬜️: "))
    if pin_enter==1432:
        print("Your balance is $9999")
    else:
        print("Invalid Pin ❌")
elif Requirements == "withdraw":
    amount = int(input("Enter your amount 💴: "))
    pin_enter = int(input("Enter your pin ⬜️⬜️⬜️⬜️: "))
    if pin_enter==1432:
        print("Your transaction is being processed ✅")
    else:
        print("Invalid Pin ❌")