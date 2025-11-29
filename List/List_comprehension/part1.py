nums = [1,2,3]
print([x * 10 for x in nums])

name = 'colt'
print([char.upper() for char in name])

friends = ["ashley", 'colt', "munnabhai"]

print([cap[0].upper() + cap[1:] for cap in friends])

print([cap.capitalize() for cap in friends]) # using caotalize

print([num*10 for num in range(1,11)])

#converting an list of numbers to list of string

numbers = [1,2,3,4,5]

string_list = [str(num) for num in numbers]
print(string_list)


# small exercise1

l1 = [1,2,3,4,5,6,7,8,9,10]
l2 = ["ashley", 'colt', "munnabhai"]

answer1 = [char[0] for char in l2] 
print(answer1) #['a', 'c', 'm']

answer2 = [i for i in l1 if i%2 == 0]
print(answer2) #[2, 4, 6, 8, 10]

print([re[::-1]  for re in l2]) #reverse a string

# small exercise2

num1 = [1,2,3,4]
num2 = [3,4,5,6]

#output -  [3,4] common or intersection 

i1 = [val for val in [1,2,3,4] if val in [3,4,5,6]]
print(i1)

