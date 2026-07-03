print("Welcome to Instant Discout System")
x=int(input("Enter The Price: "))
if(x<100):
    y=0
elif(x<500):
    y=.1
else:
    y=.2
z=x-(x*y)
print(f"Discout= {x*y}\nPrice After Discount={z}")