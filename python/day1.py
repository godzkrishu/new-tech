############ basic of python ###########
# 4 indent or one tab  space required for child

# int,float , str , bool are the data type

# print statement
# name = input("Enter your name: ")
# print("Your name is", name)
#taking input in particular formate 
# age = int(input("Enter your age: "))
# print(age + 1)
name = "krishna"
age = 22

print(f"hello {name} of age {age}") #best practice 
print("hello {} of age {}".format(name, age))#rarely used 
print("hello", name, "of age", age)#(simple but not recommended)








a=10
b=20
print(a // b)  # Floor division → 3
print(a % b)   # Modulus (remainder) → 1
print(a ** b)  # Power → 10^20

# conditional statment
# == euals 
# != not equals
# >= greather than equal to 
# is  object identity 

marks = 33

if marks >= 90:
    print("Grade A")
elif marks >= 60 or marks >=50:
    print("Grade B")
elif marks <=50 and marks>=40:
    print("Grade C")
elif not marks == 30:
    print("Grade D")
else:
    print('not found')    


a =[1,2,3]
b= [1,2,3]
print(a==b)# return true becouse the values are same 
print(a is b) # return false becouse values are same but both are diffrent object(different ids) eg id(a)!=id(b)

b=a
print(a is b) # true becouse a and b become  same object 
