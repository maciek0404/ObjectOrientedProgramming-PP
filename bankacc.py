class Bankacc:
    def __init__(self,accnumber):
        self.accnumber = accnumber
        self.balance = 0 
    
    def deposit(self,depo):
        clean_number = self.accnumber.replace(" ", "") ## Usunięcie białych znaków
        if len(clean_number) == 26:
            self.balance += depo
            print(f"Deposited {depo} PLN")
        else:
            print("Account number is incorrect")
    
    def withdraw(self,withdr):
        if self.balance >= withdr:
            self.balance -= withdr
            print(f"Withrdrew {withdr} PLN")
        else:
            print("Insufficient funds")

    def status(self):
        print(f"Bank Account No: {self.accnumber}")
        print(f"Balance: PLN {self.balance}")
        print()


    
    