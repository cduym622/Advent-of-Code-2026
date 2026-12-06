# read input data in on individual lines
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read().splitlines()

# get the counts of each id in a hashmap
# K: id V: count
counts = {}
for x in content:
    if x not in counts:
        counts[x] = 1
    else:
        counts[x] = counts[x] + 1

# turn hashmap into list of lists where the index in the list represents the count
repeats = []
for x, y in counts.items():
    if y > len(repeats):
        while y >= len(repeats):
            repeats.append([])
    repeats[y-1].append(x)

print(repeats)

# get x number of the most occuring ids and multiply them
numAnswers = 3
answer = 1
for x in range(len(repeats) -1 , -1, -1):
    for num in repeats[x]:
        answer *= int(num)
        numAnswers -= 1
    if numAnswers == 0:
        break

print(answer)

numAnswers = 3
answer = 1
for x in range(len(repeats) -1):
    for num in repeats[x]:
        answer *= int(num)
        numAnswers -= 1
    if numAnswers == 0:
        break

print( answer)