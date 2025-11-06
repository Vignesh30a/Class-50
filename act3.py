f = open('f.txt','r')
f1 = open('f2.txt','w')
c = f.readlines()
type(c)
for i in range(1, len(c)+1):
    if(i%2!=0):
        f1.write(c[i-1])
    else:
        pass
f1.close()
f1 = open('f2.txt','r')
c1 = f1.read()
print(c1)
f.close()
f1.close()