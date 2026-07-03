py=input("Are you good at python (True/False)?")
years=int(input("Enter Years of Experience or Number of projects: "))
c=input("Are you a graduate of Computer science? Do you complete a Bootcamp? ")
if(py.lower()=="true" and (years>=2 or (c.lower()=="true"))):
    print("Congratulations, You are accepted")
else:
    print("Sorry You aren't efficient to this job")
