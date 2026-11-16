'''
numbers = []
i = 1

while i <= 5:
    numbers.append(i)
    i += 1

print(numbers)


numbers = [1, 2, 3, 4, 5]

print(numbers[0])
print(numbers[-1])

numbers = [1, 2, 3, 4, 5]

total = 0

for i in numbers:
    total += i
print(total)

x= [1, 2, 3, 4, 5]

max= [0]
for i in x:
    if max < i:
        max = i
print(max)

 
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)


numbers = [1, 2, 3, 2, 4, 1, 5]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)



x = [2, 3, 4]
y = [6, 8, 9]

x.extend(y)

print(x)

numbers = [1, -2, 3, -4, 5, -6]

positive = []
negative = []

i = 0

while i < len(numbers):
    if numbers[i] > 0:
        positive.append(numbers[i])
    else:
        negative.append(numbers[i])
    i += 1

print("Positive numbers:", positive)
print("Negative numbers:", negative)


words = ["blue", "bri", "ricky", "dog"]

long_words = []

i = 0

while i < len(words):
    if len(words[i]) > 4:
        long_words.append(words[i])
    i += 1

print(long_words)


numbers = [1, 2, 3, 4, 5]

squares = [x**2 for x in numbers]

print(squares)



my_tuple = (1, 2, 3, 4)

my_tuple = my_tuple + (5,)

print(my_tuple)


my_tuple = (1, 2, 3, 4, 5)

x = list(my_tuple)
x.remove(3)

my_tuple = tuple(x)

print(my_tuple)

my_tuple = (1, 2, 3, 4, 5)

item = 3

if item in my_tuple:
    print("Element exists in the tuple")
else:
    print("Element does not exist in the tuple")

    '''
