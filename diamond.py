num = 1
n = 9
for i in range(1, n + 1):
    print(" " * (n - i), end ="")
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

for i in range(n - 1, 0, -1):
    print(" " * (n - i), end="")
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()