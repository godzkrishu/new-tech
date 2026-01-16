#############  list tutorial############
course = ['game', 'python', 'data science', 'web development']
course2 = ['physic', 'java', 'Ai']
print(course)  # Output:  ['game', 'python', 'data science', 'web development']
print(course[2])  # Output: data science
print(course[-1]) # Output: web development
print(course[0:2]) # from 0 to 1 not include the 2(game,pyhton)
print(len(course)) #4
course.append('Art') # add at last
course.insert(0,"first") #add at the 0th index
course.extend(course2) #it add the course2 to course ['game', 'python', 'data science', 'web development''physic', 'java', 'Ai']
course.append(course2) #it insert the course2  list in course ['game', 'python', 'data science', 'web development'['physic', 'java', 'Ai']]

course.remove('game') #remove the math 
course.pop()#remove the last element 'web development' also return the value 



#  mathmatical function
nums = [1,2,46,63,0,6,8,9]
nums.sort() #sort inplace 
nums.sort(reverse=True)#sort in decending order 
newSortedList = sorted(nums)# return the ordet new list
max(nums)
print(course.index('python')) #return 0 if exist 
print('python' in course) #return 0 if exist 

# //loops
for cr in course:
    print(cr) #print name

for index, name in enumerate(course, start=1):
    print(index,name)

#joinig list 
newJoindCourse = ', '.join(course) # print String game, python, data science
newSplitedCourse = newJoindCourse.split(' ,') # give list 




############# Tuple(immutable list) we cant modify once created############
tupleCourse = ('game', 'python', 'data science', 'web development')
# tupleCourse[0]='poem'#not allowed

 
############# sets (store only the unique value) and order not matter ( chnage every time)############

cs_course = {'java', 'python', 'devops', 'mmlops','math','design'}
art_course={'math', 'History','art', 'design'}


print(cs_course)#print in any order 
print(cs_course.intersection(art_course))#print common subject 
print(cs_course.union(art_course))#print the all subjects

# creating empty list , set and tuple

empty_list = []
empty_list = list()#object of list 


empty_tuple = ()
empty_tuple = tuple()

empty_dict = {}# this is dictionaries
empty_set = set() # thi is set




############# Dictionaries or Map (key value pair )############


student = {
    'name':"krishna chauhan",
    'age':24,
    'job':'flutter-developer',
    'course':['math','science', 'game-development']
}

print(student)
print(student['age'])#print key but throw wrror if the key not exist 
# print(student['class'])# throw error so we use get method
print(student.get('name'))
print(student.get('class'))#not throw error 

student['section']='A' #it inssert or update new value 
student.update(
    { 
    'name':'ultron', 
    'age':22,
    'phone':76534#insert new value also 
      }
    )
print(student)
print(student.keys()) # print all keys
print(student.values()) # print all values
print(student.items()) #print all key value pair ('name', 'ultron'), ('age', 22),....

for key in student:
    print(key) #print only keys
for key,values in student.items():
    print(key,values)    



del student['age'] #delete the value 
phone =student.pop('phone') #delte the value also return the value 
print("deleted phone",phone)