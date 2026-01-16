def hello_fun(greeting, name="Krishna"):  # here greeting is positional argument and name is MAP(dictionaries)
    print(f" {greeting} {name} ")
    return f"age:22"

hello_fun('hello')#hello Krishna  take default value
hello_fun('hello', name='ultron') # hello ultron


#  standard ways of taking parameter
def student_info(*args,**kwargs):
    print(args)
    print(kwargs)

   
student_info('Krishna','ultron',job='flutter developer', age = 22) 
#args ('Krishna', 'ultron')  optional argument 
#kwargs {'job': 'flutter developer', 'age': 22}

course = ['MAth','ARt','Science']
info = {
    'name':'Krishna',
    'age':22
}
student_info(*course,**info) # we should have to pass like this when we pass variable  instead  direct  value 




####some exersice on funtion###

month_days = [0,31,28,31,30,31,30,31,31,30,31,30,31]

def is_leap(year):
    return year%4==0 and (year%100!=0 or year%400==0) # year divisible by 4 and not by 100 or completly divisible by 400



def days_in_month(month):
     if  not 1<= month <=12:
         return 'Invalid Month'
     elif  month==2 and is_leap(month):
         return 29
     else:
       return month_days[month]     
      
print(days_in_month(9))