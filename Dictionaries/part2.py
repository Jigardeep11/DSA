#dictionaies method

#1st method - copy()
d = dict(a=1,b=2,c=3)

c = d.copy()

print(c)
print(c is d) # check if they are in same memory or not

#2nd method = fromkeys() -- create a key-value pairs from the comma separated value

{}.fromkeys("name","colt bhai")

unknown_user = {}.fromkeys(['a','b','c','d','e'], 'unknown') # instead of {} we can use dict
print(unknown_user)

#3 method - get -- retrives a key in an object and resturn none instead of a key error if the key does not exist


print(d.get('a'))

print(d.get("e"))