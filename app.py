import random 
rd = random.Random()
seed = int(rd.random()*100)
rd.seed(seed)
prob = int(rd.random()*100)
l=None
v = 0
while(l!=prob):
    print("tentativas:" + str(v)) 

    l =int(input("adivinhe :"))
    if (l>prob):
        print("menor")
    if (l<prob):
        print("maior")
    v+=1
    print(" ")
    
print("win")
print("tentativas:")
print(v)



