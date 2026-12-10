
details={
    "name":"praba",
    "age":23,
    "city":"salem",
    "avg":77.8,
    "pass":True,
    
}
details["role"]="IT"
details["age"]=24
print(details)
print(details.keys())
print(details.keys())
print(details.values())
print(details.items())
print(details.get("name"))


# for key , value in details.items():
#     print("key :",key , "value :",value)


for key in details:
    print(key ,details.get(key))

