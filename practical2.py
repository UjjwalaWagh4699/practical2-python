print("----- Right Half Pyramid -----")
for i in range(1, 7):
    print("* " * i)

print("\n----- Full Pyramid -----")
for i in range(5, 0, -1):
    print(" " * (5 - i) + "* " * i)

print("\n----- Even Numbers (1 to 100) -----")
even = list(range(2, 101, 2))

print("Even numbers:", even)
print("Minimum:", min(even))
print("Maximum:", max(even))
print("Sum:", sum(even))