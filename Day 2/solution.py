with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()

    print(content)

'''
BRUTE FORCE PART 1
r = {"o":1, "y":2, "g":3, "b":4, "v":5, "r":6}
o = {"o":6, "y":1, "g":2, "b":3, "v":4, "r":5}
y = {"o":5, "y":6, "g":1, "b":2, "v":3, "r":4}
g = {"o":4, "y":5, "g":6, "b":1, "v":2, "r":3}
b = {"o":3, "y":4, "g":5, "b":6, "v":1, "r":2}
v = {"o":2, "y":3, "g":4, "b":5, "v":6, "r":1}

for letter in content:
    if prevLetter == "r":
        steps += r.get(letter)
    if prevLetter == "o":
            steps += o.get(letter)
    if prevLetter == "y":
            steps += y.get(letter)
    if prevLetter == "g":
            steps += g.get(letter)
    if prevLetter == "b":
        steps += b.get(letter)
    if prevLetter == "v":
            steps += v.get(letter)
    prevLetter = letter

print(steps)
'''
# Part 1
prevLetter = "r"
steps = 0

pattern = "roygbv"

for letter in content:
    prevLetterIndex = pattern.index(prevLetter)
    letterIndex = pattern.index(letter)
    
    if letter == prevLetter:
        steps += 6
    elif prevLetterIndex < letterIndex:
        steps += (letterIndex - prevLetterIndex)
    else:
         steps += len(pattern) - (prevLetterIndex - letterIndex)

    prevLetter = letter

print(steps)

# PART 2
counts = {}

for x in content:
    if x in counts:
        counts[x] = counts[x] + 1
    else:
        counts[x] = 1

maxPattern = 'rvbgyo'
patLen = len(maxPattern)
startingPos = 0

answer = 0
for y in maxPattern:
    if y in counts:
        step = (patLen - startingPos)
        mult = (patLen * (counts[y]-1))
        answer += step + mult
        startingPos = 0
    else:
        startingPos += 1
    if startingPos == 0:
        startingPos += 1

print(answer)