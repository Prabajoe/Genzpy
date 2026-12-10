# num=1

# while num<=10:

#     print(num)

#     num+=1
# num1=10
# while num1>0:

#     print(num1)

#     num1-=1


# number=int(input("enter the number"))
# rev=0


# while number>0:

#     digit=number%10
#     rev=rev*10+digit

#     number//=10

# print(rev)

prime=12
count=0
num=1
while num<=prime:

    if prime%num==0:
       count+=1

    num+=1

if count==2:
    print("prime")
else:
    print("not a prime")