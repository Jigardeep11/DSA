# a data structure that consist of key value pair - we can use the keys to descrbe the data and the values to represent the data

#1st way
instructor = {
    "name": "Colt",
    "ownns_dogs" : "True",
    "course": 1
}


#2nd way
instructor2 = dict(key = "value", k2 = 2, k3 = True)

print(instructor2)

print(instructor["name"] + " " + instructor["ownns_dogs"])

for v in instructor.values(): #we can use .keys() to access keys
    print(v)

#if we want to access both 1st way
for v in instructor.items(): 
    print(v)

#2nd way

for k,v in instructor.items():
    print(f"key is {k},  value is {v}")

print("///////")
print("nn" in instructor) # to check if the key is present or not 
print("Colt" in instructor.values()) # to check if the value is present or not