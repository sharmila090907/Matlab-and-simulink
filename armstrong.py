n = int(input())
temp = n
power = len(str(n))
total = 0

while n > 0:
    digit = n % 10
    total = total + digit ** power
    n //= 10

if total == temp:
    print("Armstrong")
else:
    print("Not Armstrong")