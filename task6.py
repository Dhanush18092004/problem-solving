t=input()
k=int(input())
if t=="p":
    tot = k * 30
elif t=="L":
    tot = k* 20
else:
    tot = k * 15

tax = tot *10/100
total =tot + tax
print(int(total))