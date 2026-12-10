# username=input("enter the name : ")
# password=input("enter the password : ")

# if username=="admin":

#     if password=="123456":
#         print("login successfull")
#     else:
#         print("invalid password")
#         print("login failed")
# else:
#     print("invalid username")
#     print("login failed")


# emp_exp=int(input("Enter the experience"))
# emp_salary=int(input("Enter the salary"))

# if emp_exp>=2:

#     if emp_salary>=20000:
#         print("bonus 10000")
#     else:
#         print("bonus 5000")
# else :
#     if emp_salary >=20000:
#       print("bonus 2000")
#     else:
#         print("no bonus")


# citizen=input("enter the country name : ")
# age=int(input("enter the age : "))

# if citizen=="india":

#     if age>=18:
#         print("eligible for voting")
#     else:
#         print("not eligible for voting")
# else:
#       print("not eligible for voting")


mark=int(input("enter the mark : "))

if mark>=50:
    if mark>=90 and mark<=100:
     print("grade A")
    elif mark>=80 and mark<90:
        print("grade B")
    elif mark>=70 and mark<80:
            print("grade C")
    elif  mark>=60 and mark<70:
            print("grade D")
    else:
         print("grade E")
else:
    print("sorry you have not pass the exam")

    
    

