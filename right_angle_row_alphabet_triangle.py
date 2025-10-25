print("      Right-Angled Repeated Row-Wise Alphabet Triangle      ")
print("------------------------------------------------------------")

n = int(input("\nEnter number of rows: "))

for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + i - 1), end=" ")
    print()
