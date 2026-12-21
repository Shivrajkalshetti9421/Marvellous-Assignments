# write a code to display datatype
#memory address size in bytes

import sys

user1 = input("enter the values: ")





print("Datatype:",type(user1))
print("Address memory:",id(user1))
print("size bytes:",sys.getsizeof(user1))