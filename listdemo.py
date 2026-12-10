# fruits=["apple","kiwi","banana","orange","kiwi","watermelon"]
# print(fruits)
# fruits[-1]="pineapple"
# print(fruits[0:4])
# print(fruits[-1])
# for fruit in fruits:
#     print(fruit)
# print(len(fruits))
# # print(type(fruits))


# numbers=[1,2,3,4,5,6]
# sum=0
# for i in numbers:
#     sum+=i
# print(sum)
# num=[12]

# numbers.append(8)
# numbers.insert(2,100)
# print(numbers)
# numbers.pop()
# numbers.remove(1)
# # numbers.clear()
# numbers.extend(num)
# numbers.reverse()
# print(numbers.index(2))
# print(fruits.index("apple"))
# print(fruits.count("kiwi"))
# fruits.sort()
# numbers.sort()
# print(fruits)
# print(numbers)
# num2=numbers.copy()
# print(num2)


# print(sum(numbers))
# print(max(numbers))
# print(min(numbers))
# print(sorted(numbers))


numbers=[1,2,1,4,5,2,3,3]
remove_duplicate=[]
for num in numbers:

    if num not in remove_duplicate:
        remove_duplicate.append(num)

print(remove_duplicate)


numbers=[1,2,3,4,6,7,8]

n=8

total_sum=0

for num in range(1,n+1):
   total_sum+=num

actual_sum=0
for i in numbers:
    actual_sum+=i

missing=total_sum-actual_sum
print(missing)

num=[1,2,3,10,4,5]
largest=0

for i in num:
    if i>largest:
        largest=i

print(largest)

num1=[1,2,3,4,5]
num2=[3,4,5,6,7]
common=[]
for i in num1:
    if i  in num2:
        common.append(i)
print(common)

find=[1,2,3,4,5]
even=[]
odd=[]

for i in find:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)

print(even)
print(odd)

move=[1,2,0,3,2,0,10,0,12]
count=0
zero_last=[]

for i in move:

    if i==0:
        count+=1

    else:
      zero_last.append(i)

for i in range(count):
    zero_last.append(0)

print(zero_last)