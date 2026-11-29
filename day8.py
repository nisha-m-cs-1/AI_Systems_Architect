topic=input("Enter your Topic name:").strip()
ref=input("Enter your refereneces: ").strip()
topic_1=set(topic.lower().split())
ref_1=set(ref.lower().split())
match=topic_1 & ref_1
count_1=len(match)
count_2=len(topic_1)
first=topic[0:5].upper()
last=topic[-4:].upper()
score=(count_1/count_2)*100
print("-----------------------------------------------------------------------------")
print(f"Research Topic: {topic}")
print(f"Total number of words in Topic: {count_2}")
print(f"First 5 characters in Topic: {first}")
print(f"Last 4 charcaters in Topic: {last}")
print(f"Research Topic score: {score:.1f}%")
if score>=75.0 and count_2>=3:
    print("STATUS: Verified (AUTO-APPROVED)")
elif score>=40.0:
    print("STATUS: HUMAN REVIEW NEEDED (ESCALATED)")
else:
    print("STATUS: REJECTED (UNSUPPORTED/LOW CONFIDENCE)")