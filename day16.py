while True:
    claim=input("enter your topics (enter \'stop\' to exit): ").strip()
    if claim.lower()=="stop":
        print("All the topices are stored permenantly in the audit_log.txt file")
        break
with open("audit_log.txt",'a') as file:
    file.write(claim+"\n")
print("Saved the topics to the file")