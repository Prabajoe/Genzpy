
# print("start")

# try:  
 
#     a=int(input("enter the number"))
#     b=int(input("enter the number"))
#     c=a/b
#     print(c)

#     # print(name)

#     # demo="hello"+8
#     # print(demo)
#     # num=[1,2,3,4]
#     # print(num[4])
# except Exception as e:
#     print(e)
# finally:
#     print("execution done")




# print("end")
class AgeInvalidError(Exception):
   pass

print("start")
try:
    age=int(input("enter the age : "))
    print(age)
    if age<=0:
     raise AgeInvalidError("enter the valid age")
    
except Exception as e:
    print(e)

finally:
    print("execution is done")

print("end")

