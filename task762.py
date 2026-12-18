source_file = input()
dest_file = input()

with open(source_file, "r", encoding="utf-8") as infile:
    content = infile.read()

with open(dest_file, "w", encoding="utf-8") as outfile:
    outfile.write(content)
