from pathlib import Path
import random
import string
import json


class Bank:
    dataBase = "data.json"
    data = []

    def __init__(self):
        try:
            if Path(self.dataBase).exists():
                with open(self.dataBase, "r") as file:
                    self.data = json.load(file)
            else:
                print("No database found")
        except Exception as e:
            print("Error loading database:", str(e))

    def update(self):
        with open(self.dataBase, "w") as file:
            file.write(json.dumps(self.data))

    @classmethod
    def __generateAccountNumber(cls):
        alph = "".join(random.choices(string.ascii_uppercase, k=4))
        num = "".join(random.choices(string.digits, k=6))
        acc_id = alph + num
        return acc_id

    def createAccount(self):
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "gender": input("Enter your gender: "),
            "email": input("Enter your email: "),
            "pin": input("Enter your pin: "),
            "account_number": Bank.__generateAccountNumber(),
            "balance": 0,
        }
        if info["age"] < 18 or len(str(info["pin"])) != 4:
            print("Invalid age or pin")
        else:
            print("Account created successfully")
            self.data.append(info)
            self.update()
            print(
                "Your account number is: ",
                info["account_number"],
                "Please remember it for future use",
            )

    def depositMoney(self):
        acc_num = input("Enter your account number: ")
        pin = input("Enter your pin: ")

        userdata = [
            i for i in self.data if i["account_number"] == acc_num and i["pin"] == pin
        ]

        if not userdata:
            print("Invalid account number or pin")
        else:
            amount = int(input("Enter the amount to deposit: "))
            if amount <= 0:
                print("Invalid amount")
            else:
                userdata[0]["balance"] += amount
                self.update()
                print("Amount deposited successfully")

    def withdrawMoney(self):
        acc_num = input("Enter your account number: ")
        pin = input("Enter your pin: ")

        userdata = [
            i for i in self.data if i["account_number"] == acc_num and i["pin"] == pin
        ]

        if not userdata:
            print("Invalid account number or pin")
        else:
            amount = int(input("Enter the amount to withdraw: "))
            if amount <= 0:
                print("Invalid amount")
            elif amount > userdata[0]["balance"]:
                print("Insufficient balance")
            else:
                userdata[0]["balance"] -= amount
                self.update()
                print("Amount withdrawn successfully")

    def accountInquiry(self):
        acc_num = input("Enter your account number: ")
        pin = input("Enter your pin: ")

        userdata = [
            i for i in self.data if i["account_number"] == acc_num and i["pin"] == pin
        ]

        if not userdata:
            print("Invalid account number or pin")
            return

        user = userdata[0]

        while True:
            print("\n===== Account Details =====")
            print("1. Name:", user["name"])
            print("2. Email:", user["email"])
            print("3. Balance:", user["balance"])
            print("4. Change Name")
            print("5. Change PIN")
            print("6. Change Email")
            print("7. Exit")

            choice = input("Select option: ")

            if choice == "4":
                new_name = input("Enter new name: ").strip()
                if new_name:
                    user["name"] = new_name
                    self.update()
                    print("Name updated successfully")
                else:
                    print("Invalid name")

            elif choice == "5":
                new_pin = input("Enter new 4-digit PIN: ")
                if new_pin.isdigit() and len(new_pin) == 4:
                    user["pin"] = new_pin
                    self.update()
                    print("PIN updated successfully")
                else:
                    print("Invalid PIN")

            elif choice == "6":
                new_email = input("Enter new email: ").strip()
                if "@" in new_email and "." in new_email:
                    user["email"] = new_email
                    self.update()
                    print("Email updated successfully")
                else:
                    print("Invalid email")

            elif choice == "7":
                print("Exiting...")
                break

            else:
                print("Invalid option")
    def deleteAccount(self):
       acc_num = input("Enter your account number: ")
       pin = input("Enter your pin: ")

       for user in self.data:
          if user["account_number"] == acc_num and user["pin"] == pin:

            confirm = input("Are you sure you want to delete your account? (y/n): ")

            if confirm.lower() == "y":
                self.data.remove(user)
                self.update()
                print("Account deleted successfully")
            else:
                print("Deletion cancelled")

            return

    print("Invalid account number or pin")



user = Bank()
print("Press 1 for Create the Account")
print("Press 2 for Deposit in the Account")
print("Press 3 for Withdraw from the Account")
print("Press 4 for Update the Details Inquiry")
print("Press 5 for Delete the Account")

check = int(input("Enter the Number: "))
if check == 1:
    user.createAccount()

if check == 2:
    user.depositMoney()
if check == 3:
    user.withdrawMoney()
if check == 4:
    user.accountInquiry()
if check == 5:
    user.deleteAccount()
