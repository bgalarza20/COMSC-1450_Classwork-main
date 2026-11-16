'''
def count(c):
    if c == 0:
        print("Lift off!!")
    else:
        print(c)
        count(c-1)
count(10)

def print_range(s,e):
    if s>e:
        return
    print(s)
    print_range(s + 1, e)
print(print_range(5,10))


def fact(n):
    if n == 0:
        return 1
    return n* fact(n - 1)

print(fact(5))
print(fact(10))
print(fact(15))

def countdown_even(n):
    if n < 0 :
      print("Done")
    else:
       print(n)
       countdown_even(n-2)
countdown_even(10)
'''

def power(n):
    if n == 0:
        return 1
    else:
        return 2 * power(n-1)
print(power(3))
print(power(4))
print(power(10))
