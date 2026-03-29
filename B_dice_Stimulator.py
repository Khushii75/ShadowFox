import random

rolls = 20
count_6 = 0
count_1 = 0
two_6_row = 0

prev = 0

for i in range(rolls):
    num = random.randint(1, 6)
    print(num, end=" ")

    if num == 6:
        count_6 += 1
        if prev == 6:
            two_6_row += 1

    if num == 1:
        count_1 += 1

    prev = num

print("\nTimes rolled 6:", count_6)
print("Times rolled 1:", count_1)
print("Two 6s in a row:", two_6_row)

# Output:
# 3 6 6 2 1 6 4 6 6 ...

# Times rolled 6: 5
# Times rolled 1: 2
# Two 6s in a row: 2