initialValue =int(input())
dailyIncrease =int(input())
days =int(input())
total=0
for i in range(days):
    total +=initialValue + (i*dailyIncrease)
print(total)