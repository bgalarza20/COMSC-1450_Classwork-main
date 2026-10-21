'''
sum = 0 
for i in range(10):
    sum = sum + i
    print(sum)


def add(n):
 sum = 0 
 for i in range(n):
    sum = sum + i
    print(sum)

add(10)
add(20)
add(5)
'''

#iteration
def fact(n):
   result = 1 
   if n>0:
    for i in range(1, n + 1):
      result = result * i
    return result
print(fact(10))

#recursion
def fact(n):
  if n == 1:
    return 1
  else:
    return n * fact(n-1)

print(fact(5))
