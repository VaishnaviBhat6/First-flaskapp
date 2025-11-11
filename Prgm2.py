for i in range(1,10,2):
    print('Hello World',i)

    count=1
    while count <10:
        print('Hi',count)
        count+=2

f=['apple','banana','cherry']
print(f)
for i in f :
    print(i)
print(f[0],f[-3])
f.append("mango")
print(f)
print(len(f))
f.insert(1,"Orange")
print(f)
f.remove('apple')
print(f)
f.pop(1)
print(f)