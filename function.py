# # # def greet(): 
# # #     print("hello praba")

# # # greet() 

# # # def details(name):
# # #     print("Name :",name)
# # #     print("Age : 23")
# # #     print("City : Chennai")
# # #     print("Role : Software developer")
# # #     print("Course : MCA")
# # #     print("Gender : Male")
# # #     print("Number : 9345367576")

# # # details("joe")


# # def demo():
# #     print("hello")

# # demo()

# # def demo2(name):
# #     print("hello ",name)

# # demo2("joe")


# # def calculate():
 
# # #     return 10+20
    
# # # # print(calculate())
# # # result=calculate()
# # # print(result)

# # # def calculate2(a,b):
# # #     c=a+b
# # #     return c
# # # print(calculate2(100,200))


# # def greet(name="guest"):
# #     print("welcome",name)

# # greet("joe")


# # def demo(a,b,c):
# #     print(a)
# #     print(b)
# #     print(c)
# #     print(a+b+c)

# # demo(b=19,a=29,c=39)


# # def cal(*args):
# #     print(args[0])
# #     print(sum(args))

# # cal(1,2,3,5)


# # def demo2(**kwargs):
# #     print(kwargs)
# #     print(kwargs["name"])


# # demo2(name="praba",age=23)



# result=cal(10,20)
# print(result)

# cal=lambda a,b :a+b
# print(cal(10,20))

# sq=lambda x:x*x
# print(sq(5))

# find=lambda n :"even" if n%2==0 else "odd"
# print(find(27))

# number=[1,2,3,4,5]
# # for num in number:
# #     print(num*2)

# def cal(a):
#     return a*2

# # mapdemo=map(cal,number)
# mapdemo=map(lambda x : x*2,number)
# print(list(mapdemo))

# # for num in number:
# #     if num%2==0:
# #         print(num)

# def fill(n):
#     if n%2==0:
#         return n
# # filterdemo=filter(lambda x : x%2==0 ,number)
# filterdemo=filter(fill ,number)
# print(list(filterdemo))

# from functools import reduce

# sum=0
# for n in number:
#     sum+=n
# print(sum)
# reduceDemo=reduce(lambda  a ,b :a+b ,number)
# print(reduceDemo)


def product(a,b):
    c=a*b
    return c
def demo():
    print("hi")
