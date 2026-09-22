'''
import math
x1= 3
y1= 5
x2= 7
y2=8
dis = math.sqrt(math.pow(x2-x1,2)+ math.pow(y2-y1, 2))
print(dis)



x= int(input("enter angle in degrees: "))
import math
rad = math.radians(x)
print(math.cos(rad))
print(math.sin(rad))


v= int(input("enter a value:"))
if v < -5 or v > 105:
	print("invalid score")
elif v>=90:
    print ("A")
elif v>=80:
    print("B")
elif v>=70:
    print("C")
else:
    print("F")
    

import random
print(random.random())
print(random.choice("ABCDEF"))
number = random.randrange(10, 51, 10)
print(number)
'''

