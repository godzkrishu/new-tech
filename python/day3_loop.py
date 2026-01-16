
#######for loop #####
nums = [1,3,6,3,7]
for i in nums:
    if nums == 6 :
        print(i)
        break# also use break 
    print(i)
for i in nums:
    for ch in 'abc':
        print(i,ch)

for i in range(10):# 0 to 9 not inclue the upper limit 
    print(i)        
for i in range (1,10):# 0 to 9
    print(i)


####### while loop #####    
x=0
while  x < 10:
    print(x)
    x+=1
