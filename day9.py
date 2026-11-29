res=["Reliable AI","Fundamentals of AI"]
print("Previous Research Topics: ",res)
new=input(f"Add another research:").strip()
res.append(new)
count=len(res)
first=res[0]
last=res[-1]
print("--------------------------------------------------------------")
print("Updated Research Topics: ",res)
print("Total number of Topics: ",count)
print("First Topic: ",first)
print("Last Topic: ",last)