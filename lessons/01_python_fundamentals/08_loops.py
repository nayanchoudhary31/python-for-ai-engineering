# Loops in python

chunks: list[str] = [
    "Employee can work remotely.",
    "The company provides paid leaves.",
    "Contact HR for more information.",
]

# Loop through list
for chunk in chunks:
    print(chunk)

# Loop through string
for x in "banana":
    print(x)


# When need index we use enumerator()
for index, chunk in enumerate(chunks):
    print(f"Chunk{index}: {chunk}")

# range(start,stop,step)
# start index include, end index excluded, no of step to skip
# return range of immutable sequence of number

text_str: str = "Python is useful for building AI application."
chunk_size: int = 10

for index in range(0, len(text_str), chunk_size):
    chunk = text_str[index : index + chunk_size]
    print(f"Chunk in range: {chunk}")


# continue with for
scores: list[float] = [0.42, 0.98, 0.65, 0.23]
for score in scores:
    if score < 0.52:
        continue
    print(f"Accepted score: {score}")

accepted_scores: list[float] = []

# Break with for
for score in scores:
    if scores < 0.72:
        continue
    accepted_scores.append(score)
    if len(accepted_scores) == 2:
        break
print(accepted_scores)
