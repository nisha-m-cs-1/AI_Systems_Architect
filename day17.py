with open("audit_log.txt",'r') as file:
    lines=file.readlines()
print("Toally saved Topics: ",len(lines))
for line in lines:
    print("Save = ",line.strip())