import time

# For loop = A statement that will execute it's block of code
#            a limited amout of times.

#            While Loop = Unlimited
#            For Loop = Limited

for i in range(10):
    print(i+1)

for i in range(50,100+1,2):
    print(i)

for i in "Luigi Lucena":
    print(i)

for timer in range(10,0,-1):
    print(timer)
    time.sleep(1)
print("Happy New Year!")