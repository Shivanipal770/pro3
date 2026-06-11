#Type conversion
#x = "45"
#print(type(x))

#conversion of str to int
#print(int(x))
#print(type(x))
x=9

x +=3
x -= 1
x *=0
x /=2
print(x)

import math
#Rounding no.s
z=56.897078899
print(round(z))
print(math.floor(z))
print(math.ceil(z))
print(round(z,3))
print(math.trunc(z))

#Random No.s generation
import random
print(random.random)

#Random int geneartion
print(random.randint(1,4))

#Check whether no. is real integer 
e=9.0
print(e.is_integer())

f= 78.90
print(f.is_integer())

print(random.randint(1,100))

#Boolean Funcion
print(True)
print(False)
print(type(True))
print(bool(123))
print(bool("Hiiii"))
print(bool())
print(bool(0))
print(bool(""))
print(bool(None))

#all()  and any()
email =""
phone ="12344"
username =""
print(any([email,phone,username]))
print(all([email, phone, username ]))

#is_instance and startwith() and endswith()

print(isinstance(123, int))
print(isinstance(True, str))

print('Hello'.endswith('o'))
print('Hello'.startswith('o'))
