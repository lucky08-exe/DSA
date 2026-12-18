t = int(input(""))

def good(x):
    while x>0:
        

        x//=10

while t>0 :
    x = int(input(""))
    for i in range(2,10**9):
        if good(i) and good(x*i) == True:
            print(i)
            break

    t-=1
