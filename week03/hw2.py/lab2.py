gpa = float(input("Enter GPA: "))
sat = int(input("Enter SAT score: "))

if gpa >= 3.0 and sat >= 1100:
    print("Application Accepted")
elif gpa == 2.5:
    print("Application Pending")
elif gpa <= 2.0 and sat < 900:
    print("Application Rejected")
if gpa >= 0.0 and gpa <= 4.0:
    print("Invalid GPA")
