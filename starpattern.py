for i in range(0,5):
    for j in range(0,5):
        print("*",end="  ")
    print()



for i in range(1,5):
    for j in range(1,5):
        print(i,end="  ")
    print()


for i in range(1,5):
    for j in range(1,5):
        print(j,end="  ")
    print()


for i in range(1,5):
    for j in range(1,i+1):
        print(j,end="  ")
    print()

for i in range(1,5):
    for j in range(1,i+1):
        print(i,end="  ")
    print()


for i in range(1,6):
    for j in range(1,i+1):
        print(i*2,end=" ")
    print()



for i in range(1,6):
    for j in range(1,6):
        if i%2==0:
           print("*",end="  ")
        else:
            print("#",end="  ")
    print()


for i in range(1,6):
    for j in range(0,5):
        print(i+j,end=" ")
    print()



for i in range(1,6):
    for j in range(1,6):
        if j%2==0:
            print("#", end=" ")
        else:
            print("* ",end=" ")
    print()


for i in range(5,1,-1):
    for j in range(1,i):
        print("*",end=" ")
    print()
        
 