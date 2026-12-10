# name=input("enter the name")
# count=0
# for o  in name:
#    if o=="a" or o=="e" or o=="i" or o=="o" or o=="u":
#       count+=1

# print("number of vowels in name : ",count)

# for i in range(1,11):
#    if i%2==0:
#     print(i)


sum=0
for i in range(11):
   
   if i%2!=0:
    sum+=i
    print(sum)



# a=0
# b=1
# series=int(input("enter the number"))

# for i in range(series):
#     print(a)
#     c=a+b
#     a=b
#     b=c


num=121
num2=num
rev=0

for i in range(len(str(num))):
    if num>0:
      digit=num%10
      rev=rev*10+digit

      num//=10

if num2==rev:
   print("palindrome" ,rev)
else:
    print("not palindrome",rev ,num)
   




   

   
