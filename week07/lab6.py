'''
check = lambda x, y: x  if x > y else y 
print(check(3, 5))
print(check(4, 8))
print(check(10, 7))

check = lambda x: "even" if x%2==0 else "odd"
print(check(4))
print(check(5))
print(check(6))

check = lambda x: "positive" if x>=0 else "negative"
print(check(-4))
print(check(8))
print(check(22))

check= lambda radius: radius*3.14
print(check(2))
print(check(10))
print(check(6))

def add(x,y):
    return x+y

def sub(x,y):
    return x-y

def main():
  print("hello")
x= int(input("Enter  number: "))
print(add(3,4))
print(sub(10,3))

x=" houston"
print(x.upper())
print(x.lower())
print(x.startswith("O"))
print(x.endswith("n"))

print(dir(x))
print(len(x[2]))

def validate_access_code(raw_code):
    x = raw_code.strip().lower()

    if x.startswith("admin") and x.endswith("2026"):
        return True
    else:
        return False



raw_code=input("Enter raw code: ")
if  validate_access_code(raw_code) == True:
    print("Access granted")
else:
    print("Access denied")

def audit_text_stream(flagged_word):
    occurrence_total = 0

    while True:
        sentence = input("Enter a sentence: ")

        if sentence.lower() == "exit":
            break

        sentence = sentence.lower()
        occurrence_total += sentence.count(flagged_word.lower())

    return occurrence_total

flagged_word = input("Enter flagged word: ")
print("Total occurrences of flagged word: ", audit_text_stream(flagged_word))


file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "r")
content= file.read()
print(content)

file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/lambda.py", "r")
content= file.read()
print(content)

file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "r")
for i in file:
     print(i.upper().strip())

file.close()

file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "r")
total = 0 
for i in file:
    total = total + int(i)

print("Total sum: ", total)
file.close()


file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "w")

file.write("hello\n")
file.write("ust\n")
file.write("2026\n")
file.close()

file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "w")

file.write(input("enter your name: ") + "\n")

file.close()


file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "a")
file.write("\njhdgfjshdgf")

file.close()


file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "r")
total = 0 
c = 0
for i in file:
    c = c +1
    total = total + int(i) 
    
avg= total / c

print("Total avergage: ", avg)
file.close()

file= open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "r")
total = 0 
for i in file:
    if int(i) % 2 == 0:
        total = total + int(i) 
    

print("even numbers: ", total)
file.close()


with open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw.txt", "r") as infile:

 with open("/Users/bri/Downloads/COMSC-1450_Classwork-main/week7/cw2.txt", "w") as outfile:
  for i in infile:
   outfile.write(i.upper())

   '''
x= []
total= 0
for i in range(5):
    n = int(input("Enter a number: "))
    x.append(n)
    total += n

print(x)
print(f"Total: {total}")