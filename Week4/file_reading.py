#writing "w" -create/overwrite
with open("diary.txt","w") as f:
    f.write("Today, I learned about files.\n")
    f.write("They make my programs remember.\n")

#reading "r"
with open("diary.txt","r") as f:
    content=f.read()
print(content)

#appending "a"
with open("diary.txt","a") as f:
    f.write("Appended lines succeed the old lines.\n")

#reading line by line
with open("diary.txt","r") as f:
    first_line=f.readline()
    second_line=f.readline()
    print(first_line)
    print(second_line)
    for line in f:
            print(line.strip())

# with open("diary.txt","r") as f:
#     for line in f:
#             print(line.strip())
#readlines() creates a list of the contents of the file - 0-based
with open("diary.txt","r") as f:
     lines=f.readlines()
     print(lines[2])