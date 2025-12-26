with open("file1.txt", "r") as f1:
    data1 = f1.read()

with open("file2.txt", "r") as f2:
    data2 = f2.read()

data1 += "\n"
data1 += data2

print("Merging two files...")

with open("MergedFile.txt", "w") as f:
    f.write(data1)
