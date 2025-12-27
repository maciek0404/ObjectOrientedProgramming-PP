from bankacc import Bankacc

def main():
    bnk = Bankacc("12 3456 5555 9090 1111 0000 7722")

    bnk.status()
    bnk.deposit(25.30) 
    print()

    bnk.status()
    bnk.withdraw(31.70)
    print()

    bnk.status()
    print()
    
    bnk.withdraw(14)
    bnk.status()
    



if __name__ == "__main__":
    main()