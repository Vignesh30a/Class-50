f1 = open('f1.txt','r')
f2 = open('f2.txt','w')
for x in f1.readlines():
    if not(x.startswith('awakened')):
        f2.write(x)
f2.close()
f1.close()
f2o = open('f2.txt','r')
print(f2o.read())
f2o.close()