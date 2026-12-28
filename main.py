num = 10
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
num = -5
if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")
print("\nNumbers from 1 to 10:")
for i in range(1, 11):
    print(i)
num = 5
print("\nMultiplication Table:")
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
i = 1
total = 0
while i <= 10:
    total = total + i
    i = i + 1
print("\nSum of First 10 Numbers:", total)

