name="vaishnavi"
age=20
b=True
print(type(name))
print(type(age))
print(type(b))

name=input('Enetr your name:')
print("Hello",name)
age=int(input('Enter your age:'))
if age>18 and age<21:
    print("Eligible for voting")
elif age>21:
    print("Eligible for voting and clubbing")
else:
    print('Not eligible for both voting and clubbing')