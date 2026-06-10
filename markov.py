import random

# Training data
text = "I love AI and I love coding in Python and AI is fun"

# Split words
words = text.split()

# Markov chain dictionary
markov_chain = {}

# Build model
for i in range(len(words) - 1):
    current = words[i]
    next_word = words[i + 1]

    if current not in markov_chain:
        markov_chain[current] = []

    markov_chain[current].append(next_word)

# Generate text function
def generate_text(start_word, length=10):
    word = start_word
    result = [word]

    for _ in range(length):
        if word in markov_chain:
            word = random.choice(markov_chain[word])
            result.append(word)
        else:
            break

    return " ".join(result)

# Run program
print("Generated Text:\n")
print(generate_text("I", 15))