# joel  moore                     12/31/2025     age.py

'''
the "assert"
www.softwaretestinghelp.com

'''

def getAge(age):
    assert age>0, 'Age cannot be less than zero.'
    print(f'OK, your age is {age:3d}')

getAge(-1)
