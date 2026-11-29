paper=input("Enter your research paper name:\n").strip().upper()
cgpa=float(input("Enter your CGPA:\n"))
final_paper= "AI"in paper
final_cgpa=cgpa>=8.0
print(f"Your Research: {paper}\n")
print(f"Your CGPA: {cgpa}\n")
if(final_cgpa and final_paper):
    print("Possible to get the Scholarship")
elif(final_cgpa or final_paper):
    print("Need improvement")
else:
    print("start from the scratch")