balance=int(input())
withdraw=int(input())

if withdraw <=balance:
    print(balance-withdraw)
else:
    print("insufficient Balance")