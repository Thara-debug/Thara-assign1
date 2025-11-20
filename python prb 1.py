'''Create a python program that ask the user how far they want to travel.If they want to travel less than 
three miles tell them to ride a bicycle. If they want to they want to travel more than three miles but less three hundred miles,
tell them to ride a motor-cycle. If they want to travel three hundred miles or more, tell them to drive a super-car'''

D=int(input("Enter the distance needed to be travelled:"))

if(D>0 and D<=3):
    print("Ride a bicycle")
elif(D>3 and D<300):
    print("Ride a motor-cycle")
elif(D>=300):
    print("Drive a super-car")
else:
    print("invalid distance")