def verify(claim,ref):
    claim_words=set(claim.lower().split())
    ref_words=set(ref.lower().split())
    if len(claim_words)==0:
        return "Empty Topic"
    score=(len(claim_words&ref_words)/len(claim_words))*100
    if score>=75.0:
        return "Auto-Approved"
    elif score>=40.0:
        return "Human Review"
    else:
        return "Rejected"
u_claim=input("Enter your Topics: ")
u_ref=input("Enter your references: ")
result=verify(u_claim,u_ref)
print("RESULT: ",result)