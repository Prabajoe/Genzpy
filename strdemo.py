# text='hello "world"'
# text1="I'am a good boy"
# para='''In Python, a string is an immutable sequence of characters used to represent textual data.
#  The formal name of the string type is str
# '''
# name="joe"
# age=23
# details=f"my name is {name} and my age is {age}"
# print(text)
# print(text1)
# print(para)
# print(details)
subject="python"
print(subject[0])
print(subject[4])
print(subject[2])
print(subject[5])
print(subject[-1])

print(subject[0:2])
print(subject[2:6])
print(subject[0:6:2])

demo="python is a programming language"
demo2="JAVA"
demo3=" hello joe "
print(demo.upper())

print(demo2.lower())
print(demo.capitalize())
print(demo.title())
print(demo.swapcase())
print(demo3.strip())
print(demo2.index("V"))
print(demo2.find("K"))
print(demo2.count("A"))
print(demo.startswith("p"))
print(demo.endswith("e"))
print(demo.split())
print(demo.replace("python","java"))
print("-".join(["2026","11" ,"19"]))
print(demo2.isalpha())
num="123"
all="hello123"
space=" "
print(num.isdigit())
print(all.isalnum())
print(space.isspace())