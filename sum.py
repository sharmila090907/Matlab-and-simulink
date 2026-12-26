n = int(input())
total = 0

while n > 0:
    digit = n % 10
    total = total + digit
    n //= 10

print(total)