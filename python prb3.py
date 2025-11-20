'''Your building a small program for a school.The user must enter the student's name and marks in three subjects.
The program should calculate the total, average, and display a grade.If marks are not between 0 and 100, show
an error message'''
stu_name=input("enter the name of the student:")
eng=int(input("Enter the marks scored in english:"))
if(eng>=85 and eng<=100):
    print("Grade A")
elif(eng>=75 and eng<85):
    print("Grade B")
elif(eng>=65 and eng<75):
    print("Grade C")
elif(eng>=0 and eng<65):
    print("Grade F")
else:
    print("error")
    
mat=int(input("Enter the marks scored in maths:"))
if(mat>=85 and mat<=100):
    print("Grade A")
elif(mat>=75 and mat<85):
    print("Grade B")
elif(mat>=65 and mat<75):
    print("Grade C")
elif(mat>=0 and mat<65):
    print("Grade F")
else:
    print("error")

    
sci=int(input("Enter the marks scored in science:"))
if(sci>=85 and sci<=100):
    print("Grade A")
elif(sci>=75 and sci<85):
    print("Grade B")
elif(sci>=65 and sci<75):
    print("Grade C")
elif(sci>=0 and sci<65):
    print("Grade F")
else:
    print("error")
    
Total=eng+mat+sci
Tot_marks=Total
Tot_per=Total/300*100
average=Total/3

print("average marks:",average)

print("Total marks:",Tot_marks)

print("Total percentage is:",Tot_per)

if(Tot_per>=85 and Tot_per<=100):
    print("Grade A")
elif(Tot_per>=75 and Tot_per<85):
    print("Grade B")
elif(Tot_per>=65 and Tot_per<75):
    print("Grade C")
elif(Tot_per>=0 and Tot_per<65):
    print("Grade F")
else:
    print("error")

