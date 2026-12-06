while True:
    claim=input("Enter your topics (Enter \'stop\' to exit): ").strip()
    if claim.lower()=="exit":
        print("Shutting Down the AI Gatekeper")
        break
    print("Recieved Claim: ",claim)