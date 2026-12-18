"""Count how often each word appears in a short sentence.

Shows string methods, a dictionary used as a counter, and dict.items().
"""

sentence = "Rain fell fast. The gauge rose. Rain kept falling."

# Clean the text before counting: lower case makes "Rain" and "rain"
# the same word; removing periods keeps punctuation out of the keys.
text = sentence.lower().replace(".", "")

# split() breaks text on whitespace into a list of words.
words = text.split()

counts = {}
for word in words:
    # get(word, 0) is the current count, or 0 on first sight of the word.
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word, count)

# Ideas to test:
#   - Remove the cleaning line and see which counts change.
#   - Add .replace(",", "") and use a sentence with commas.
#   - Find a way to print the words in alphabetical order.
#     Look up sorted() in the official docs before trying.
