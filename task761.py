
# The initial sequence
sequence = ["Python", "Ruby", "C++", "C", "Java", "Go", "JavaScript"]

# Open the file for writing
file = open("text.txt", "w", encoding="utf-8")

# Write each item on a new line
for item in sequence:
    file.write(item + "\n")

# Close the file
file.close()

# Open the file for reading
file = open("text.txt", "r", encoding="utf-8")

# Read and print each line
for line in file:
    print(line.strip())

# Close the file
file.close()