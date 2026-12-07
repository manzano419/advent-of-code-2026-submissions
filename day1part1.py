from collections import Counter

input = []

with open("input1day1.txt") as f:
    for line in f:
        input.append(int(line.strip()))

count = {}

top_three = Counter(input).most_common(3)

value = 0
for i in top_three:
    if value == 0:
        value = i[0]
    else:
        value *= i[0]

print(value)
    
