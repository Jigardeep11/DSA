numbers = dict(first = 1, second =2 , third = 3)
sq = {key: value ** 2 for key, value in numbers.items()}
print(sq)

#example 2

print({num: num** 2 for num in [1,2,3,4,5]})

#example 3

num_list = [1,2,3,4,5]

oe = {num : ("even" if num % 2 == 0 else "odd") for num in range(1,100)}
print(oe)