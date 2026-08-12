#Count Characters, Words and Lines in a File
file = open("example.txt", "r")
content = file.read()
file.close()

# Count lines
lines = content.split('\n')
line_count = len([line for line in lines if line.strip()])

# Count words
words = content.split()
word_count = len(words)

# Count characters
char_count = len(content)

print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")