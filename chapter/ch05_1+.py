print("<입력한 수를 1부터 더해드립니당>")

a = int(input("1부터 더하고 싶은 수 :"))
sum = 0

for i in range(1, a+1):
    sum = i + sum

print("당신이 입력한 수를 1부터 더하면 %d입니다" %sum)