class Bank:

    def interest(self):
        print("General Interest Rate")


class SBI(Bank):

    def interest(self):
        print("SBI Interest: 7%")


class HDFC(Bank):

    def interest(self):
        print("HDFC Interest: 6.5%")


class ICICI(Bank):

    def interest(self):
        print("ICICI Interest: 6.75%")



banks = [
    SBI(),
    HDFC(),
    ICICI()
]

for bank in banks:
    bank.interest()