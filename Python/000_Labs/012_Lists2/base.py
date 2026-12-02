import random
t = int(input("How many numbers do you want to see "))
for x in range(0, t-1):
    r = random.randrange(0,10) 
    print(str(r), end=", ")
r = random.randrange(0,10) 
print(str(r))