filename=input("Enter the file name to open: ").strip()
try:
    with open(filename,'r') as file:
     lines=file.readlines()
    print("Number of Topics: ",len(lines))
except FileNotFoundError:
    print("File not Found!")