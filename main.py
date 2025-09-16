class Bank_Account:
    def __init__(self, name, bank_name, balence) -> None:
        self.name = name
        self.bank_name = bank_name
        self.balence = balence

    def account(self):
        print(f"Bank account holder name is : {self.name}")
        print(f"Bank name is : {self.bank_name}")
        print(f"Bank balence is : {self.balence}")

    def add_money(self):
        adding_money = int(input("How much money you want to add : "))
        print(f"{adding_money} amount is added to the bank.")
        new_balence = self.balence + adding_money
        print(f"Current Bank balence is : {new_balence}")

    def take_money(self):
        taking_money = int(input("How much money you want to take : "))
        print(f"{taking_money} amount is taken to the bank.")
        new_balence = self.balence - taking_money
        print(f"Current Bank balence is : {new_balence}")

    def show_balence(self):
        print(f"Current balence is : {self.balence}")

User_info = Bank_Account("Corazon", "SBI", 2000)
User_info.account()

asking = int(input("'1' for adding money, '2' for taking money, '3' for checking money : "))

if asking == 1:
    User_info.add_money()
elif asking == 2:
    User_info.take_money()
else:
    User_info.show_balence()
