'''A traffic system records the average speed of vehicles every hour for 12 hours.Write a python program that:
Reads 12speed values (floats).Calculates the average speed. Displays whether traffic flow was "Slow" (avg<40),"Normal" (40-80),
"Fast"(avg>80)'''
s1=float(input("Enter the speed in 1st hour:"))
s2=float(input("Enter the speed in 2nt hour:"))
s3=float(input("Enter the speed in 3rt hour:"))
s4=float(input("Enter the speed in 4th hour:"))
s5=float(input("Enter the speed in 5th hour:"))
s6=float(input("Enter the speed in 6th hour:"))
s7=float(input("Enter the speed in 7th hour:"))
s8=float(input("Enter the speed in 8th hour:"))
s9=float(input("Enter the speed in 9th hour:"))
s10=float(input("Enter the speed in 10th hour:"))
s11=float(input("Enter the speed in 11th hour:"))
s12=float(input("Enter the speed in 12th hour:"))
tot=s1+s2+s3+s4+s5+s6+s7+s8+s9+s10+s11+s12
avg_sp=tot/12
print("The average speed:",avg_sp)
if(avg_sp<40):
    print("slow")
elif(avg_sp>=40 and avg_sp<=80):
    print("normal")
elif(avg_sp>80):
    print("fast")
else:
    print("invalid speed")
    