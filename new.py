#pw lectures  lect2 and 1
# varibles 
# student_name is a variable
# -marks is valid variable
#state5 is a valid variable
#4city is not a valid variable
#student-name is not a valid variable
# name='tc'
# city="shirdhi"
# state="maharasthra"
# id=24
# firstname="aditya"
# print(firstname)
# print(type(4.5))
# print(type("hi"))
# print(type(0))
# print(type(None))
# input from user

# name=input("enter your name :-")
# a=int(input("enter the number :-"))
# b=int(input("enter the number :-"))
# sum=a+b
# print("the sum of given two numbers is :-",sum)

# z="4"+"4"
# print(z)
# y="hi" + " " +"tanishk"
# print(y)
# x="a"+"b"
# print(x)


#type casting
# age=int("6")
# print(age)



#q1

# a=int(input("enter the birth age :-"))
# b=2026-a
# print("age of the person is :-",b)

#q2
# l=int(input("enter the value :-"))
# b=int(input("enter the value :-"))
# area=l*b
# print("area if the rectangle is :-",area)
#q3
# a=input('enter the name :-')
# b=int(input("enter the age :-"))
# h=float(input("enter the height in inches:-"))
# print(f"name of person is {a} his age is {b} his height is {h}")

# a=5
# b=2
# print(a+b,a-b,a*b,a**b,a/b,a%b)
# print(5*2,5/5,5+4,5-4,5%2)
#lec3
#arithmetic operator
#q1
# a=float(input("enter the number :-"))
# b=float(input("enter the number :-"))
# print(f"sum is {a+b} diff is {a-b} divide is {a/b} floor function is {a//b} power is {a**b} remainder is {a%b}")

#asssingment operators 
# x=10
# x+=2
# print(x)

# x=10
# x-=4
# print(x)

# a=10
# a*=2
# print(a)

# b=10
# b**=2
# print(b)

# c=10
# c/=2
# print(c)
# d=10
# d//=2
# print(d)

# v=10
# v%=2
# print(v)



#comparison operators

# print(5>=5)
# print(5<=5)
# print(5==5)
# print(5<5)
# print(5>5)
# print(5!=5)


#  logical   operators
#and gate
# print(4>3 and 5<7)  True

# print(4<3  and 5<2) False
 
#or gate


# print(4<3 or 5<2) 
# print(not( (3>3) and (6<3)))
# print(not((3>=3) or (6<3)))


# membership operator

# v="a" in "Aditya"

# print(v)
# ZeroD="c" not in "Aditya"
# print(ZeroD)


#desicion making

#given the age of the person , check if they are eligibile to vote.if age is at least 20,they are eligible,else not
#q1
# age=int(input("enter your age:-"))
# if (age>=20):
#     print("he/she is eligible to vote")
# else:
#     print("not eligible to vote")
#q2 take the password from the user. if it matches "hello@123" then print "welcome"

# password=input("enter the password :-")
# if password=="hello@123":
#     print("welcome")
# else:
#     print("try again")

# count=1
# while count<=10:
#     print("harshal")
#     count+=1

# for i in range(1,11,1):
#     print("harshal")

# if 2>3:
#     print("a")
# else:
#     print("b")
# marks=int(input("enter your marks:-"))
# if marks<30:
#     print("low")
# else:
#     if marks in range(31,71):
#         print("avg")
#     else:
#         print("high")
        
#else if ==elif no need for nesting 



# if 4>2:
#     print("a")

# elif 1<2:
#     print('b')
# else:
#     print('c')
# age=int(input('enter the number :-'))
# if age>=18:
#     print("he is eligible to vote")
# else:
#     print("not eligible")
# n=int(input("enter the number :-"))
# if n%2==0:
#     print("even")
# else:
#     print("odd")

# n=float(input("enter the number :-"))
# if n>0:
#     print("positive")
# elif n<0:
#     print("negative")
# else:
#     print("zero")
# a=float(input("enter the number :-"))
# b=float(input("enter the number :-"))
# if a>b:
#     print("a is greater")
# elif b>a:
#     print("b is greater")
# elif a==b:
#     print("both are equal")


# marks=int(input('enter the marks :-'))
# if marks>=90:
#     print("grade A")
# elif  marks>=75 and marks<=89:
#     print("grade B")
# elif marks>=60 and marks<=74:
#     print("grade c")
# elif marks>=40 and marks<=59:
#     print("grade d")
# else:
#     print("fail")
# bmi=float(input("enter the number :-"))
# if (bmi<18.5):
#     print("underweight")
# elif bmi>=18.5 and bmi<=25.9:
#     print("normal weight")
# elif bmi>=25.0 and bmi <=29.9:
#     print("overweight")
# elif bmi>=30:
#     print("above obese")
# a=int(input("enter the number :-"))
# if a%3==0 and a%5==0:
#     print("divisible by both 3 and 5")
# elif a%3==0 and a%5!=0:
#     print("a is only divisible by 3")
# elif a%5==0 and a%3!=0:
#     print("a is only divisible by 5")
# else:
#     print("not divisible by both 3 and 5")
# count=1             
# while count<=5:
#     print("hi")
#     count+=1

# for i in range(1,6):
#     print("hi")
# for i in range(2,11):
#     print(i)


# print(1,end="#")
# print(2)
# for i in range(1,6,1):
#     print("hi")
# for i in range(6):
#     print("hi")   it will print 6 times because by default starts with 0 and increase with 1 


# for i in range(1,6,2):
#     print("he")



# print 1 to 5 (both inclusive)
# for i in range(5):
#     print(i+1)

# print 10 to 1 (both inclusive)

# for i in range(10,0,-1):
#     print(i)
# for i in range(10):
#     print(10-i)
# for i in range(0,11,2):
#     print(i)

# for i in range(0,6,1):
#     print(i*2)

# for i in range(11):
#     if i%2==0:
#         print(i)

# for i in range(1,11,2):
#     print(i)

# for i in range(1,6,1):
#     print(2*i-1)
# for i in range(0,11,1):
#     if i%2!=0:
#         print(i)
# for  i in "aditya":
#     print(i)

#q1 given a string , print all its characters separated by "-"
# num="tanishk"

# for el in num:
#     print(el,end="-")



#q2 print the squares of all the int from 2 to 7 (both inclusive)

# for el in range(2,8,1):
#     print(el**2)

# for el in range(2,8):
#q3 print the multiplication table of 5 for its first 10 multiples
# for el in range(5,51,5):
#     print(el)
# for el in range(1,11):
#     print(el*5)
# for el in range(1,11):
#     print("5*",el,"=",5*el)

# print all the divisors of 5 from 1 to 50 (both inclusive)
# for el in range(5,51,5):
#     print("the divisors of 5 from 1 to 50 are",el/5)
# for el in range(1,51):
#     if el%5==0:
#         print(el)
# a=int(input("enter the day :-"))
# b=int(input("enter the month :-"))
# c=int(input("enter the year :-"))
# if (c%4==0 or c%400==0) and c%100!=0:
#     print("this is a leap year ",a,b,c,end='/')
# elif (b==1 or b==3 or b==5 or b==7 or b==9 or b==11) and (a>=1 and a<=31) :
#     print("date is as",a,b,c,end="/")
# elif b==2 and a<=28:
#     print("date is as",a,b,c,end="/")
# else:
#     print("date is not valid") 




# import math
# a=float(input("enter the number :-"))
# b=float(input("enter the number :-"))
# c=float(input("enter the number :-"))
# s=b**2-4*a*c
# y=s**0.5
# x1=(-b+y)/2*a
# x2=(-b-y)/2*a
# print("the root of the equation are",x1,x2)
# s=input("enter a string:-")
# result=""
# for i in range(len(s)):
#     if i%3!=0:
#         result+=s[i]


# print(result)


# n=int(input("enter the number"))
# for el in range(1,n+1):
#     print(el)


# n=int(input("enter the number :-"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)



# n=int(input("enter the number :-"))
# for i in range(n,0,-1):
#     print(i,end=",")



# n=int(input("enter the number :-"))
# k=0
# for i in range(1,n+1):
#     k+=i
# print(k)

# n=int(input("enter the number :-"))
# k=0
# for i in range(1,n+1):
#     k+=i
# print("the avg of all numbers is ",k/n)
# n=int(input('enter the number :-'))
# for i in range(1,11):
#     print(n,i,"=",i*n)
#####################################
# str1=input("enter the string :-")
# z=str1.upper()
# print(z)
# print(str1.lower())
#######################################


# print("python \njava\nc++\njavascript")
#
# f1="python "
# f1=f1.rstrip()
# print(f1)
# always use double quotes ("") because single (') can create an error when we use (') inside string ex . 'hi can't you see.'


# name="JaY"
# print(name.lower())
# print(name.upper())
# print(name.title())
############
# print(0.2+0.1)


# for i in range(4):
#     print(i)
# for ch in "python":
#     print(ch)

# for i in range(3,3): it will give nothing and no error
#     print(i)

# for i in range(2):
#     print("python")
#     print("ai")

# name="tanishk"
# for i in name:
#     if i=="a":
#         print(i)
# for i in name:
#     if i!="a":
#         print(i)


# while loops

# count=1
# while count<=5:
#     print(count)
#     count+=1


# i=1
# while i<6:
#     print(i)
#     i+=1




# i=1
# while i<=7:
#     print(i,'hi')
#     i+=1
# i=7
# while i>=1:
#     print(i,"hi")
#     i-=1
#q print all even numbers between 0 to 10 using while loop
# solution 1
# i=0
# while i<=10:
#     print(i)
#     i+=2
# solution 2
# i=0
# while i<=10:
#     if i%2==0:
#         print(i)
#     i+=1
# q print odd numbers from 0 to 10 
# i=1
# while i<=10:
#     if i%2!=0:
#         print(i)
#     i+=1
#m2
# i=1
# while i<=9:
#     print(i)
#     i+=2

# for i in range(1,10):
#     print(i)

#q print the sum of all the numbers between 1 to 10
# sum=0
# for i in range(1,11):
#     sum+=i
# print(sum)
    
# i=1
# sum=0
# while i<=10:
#     sum+=i 
#     i+=1
# print(sum)
#q print the multiplication table of till its first 10 multiple
# n=5
# for i in range(1,11):
#     print("5*",i,"=",i*n)
#     i+=1

# n=5
# i=1
# while i<=10:
#     print("5*",i,"=",i*n)
#     i+=1


# while True:
#     n=input("enter the password:-")
#     if n=="password@123":
#         print("password is correct")
    
# else:
#     print("try again")       worng code try again
    

# p=""
# password="password@123"
# while p!="":
#     p=input()
# print("correct password entered")

# password="pass@123"
# while True:
#     p=input("enter the password:-")
#     if p==password:
#         break
    
# for i in range(0,10,2):
#     if i==6:
#         break
#     print(i)       it will give output 0,2,4



# for i in range(0,10,2):
#     print(i)
#     if i==6:
#         break  it will give  output 0,2,4,6
#q print even numbers 1 to 10
# for i in range(1,11,1):
#     if i%2!=0:
#         continue
#     print(i)


# count=5
# while count>0:
#     print(count)
#     count-=2   output is 5,3,1
#from 0 to 10 do not print multipel of three
# for i in range(10):
#     if i%3==0:
#         continue
#     print(i)

# for i in range(1,6):
#     if i==3:
#         break
#     print(i)

# x=7
# while x>0:
#     if x==4:
#         break
#     print(x)     output is 7,6,5
#     x-=1

# for ch in "python":
#     if ch=="h":
#         continue
#     print(ch)

# i=1
# while i<=5:
#     if i==3:
#         i+=1  skipping this line wiill lead to an infinite loop
#         continue
#     print(i)
#     i+=1                          


# for i in range(1,11):
#     if i%2==0:
#         continue
#     if i >7:
#         break               output is 1,3,5,7
#     print(i)



# nested loops 
# for i in range(5):
#     for j in range(3):
#         print("i=",i,"j=",j)


#########list
# students=[]
# print(students)
# iterating over a list
# marks=[90,86,97,83,70]

# for i in range(len(marks)):
#     print(marks[i])


# for el in marks:
#     print(el)

# write a code to print the elements present at even indexes


# for el in range(len(marks)):
#     if el%2==0:
#         print(marks[el])
# write a code to print all the even elements in a list

# for el in range(len(marks)):
#     if marks[el]%2==0:
#         print(marks[el])

# for el in marks:
#     if el%2==0:
#         print(el)

# marks=[60,70,80,90]
# print(sum(marks))   ##shortcut

# i=0
# for el in range(len(marks)):
#     i+=marks[el]
# print(i)


#### write a code to find the average of all elements of the list
# i=0
# for el in marks:
#     i+=el
# print(i/len(marks))
    
#m2
# for el in range(len(marks)):
#     i+=marks[el]
# print(i/len(marks))

####each element will be increased by 5
# marks=[50,60,70,80]
# for i in range(len(marks)):
#     marks[i]+=5
# print(marks)


# data=[2,4,6]
# for i in range(len(data)):
#     print(i,data[i])

# nums=[2,4,6,8]
# count=0
# for i in nums:
#     if i>4:
#         count+=1

# print(count)

# items=[1,2,3]


# for i in range(len(items)):
#     items[i]*=2
# print(sum(items))

# list=[1,2,3,4]
# list.reverse()
# print(list)


# numbers=[1,2,3,4]

# for i in range(len(numbers)):
#     numbers[i]=numbers[i]+i


# print(numbers)
# marks=[65,75,85]

# total=0
# for i in marks:
#     if i>0:
#         total+=i

# print(total)

# numbers=[5,10,15,20]
# total=0
# for i in range(len(numbers)):
#     if i%2==0:
#         total+=numbers[i]


# print(total)
# a=[5,7,4,8,2,1,9]
# print(a[ : : 2])



#strings
#empty string
# s=""
# print(s)
# print(len(s))  output==0 because it is a empty string
#q print the given string in reverse order
# name="string"
# print(name[ : : -1])
#q print a number in reverse order
# no1=int(input("enter the number :-"))
# str1=str(no1)
# print(str1[ : : -1])  same to print string  in reverse order

#or m2
# list="aditya"
# for i in range(len(list)):
#     print(list[len(list)-1-i],end="")
# strings are immutable
#questions







# list="string"
# for i in range(len(list)):
#     print(list[i],end="")

#split function

# name="aditya jain"
# a=name.split()
# print(a)



# n="hi my name is tanishk "
# for elem in n:
#     print(elem,end="")


# word="PYTHON"
# result=""
# for i in range(len(word)):
#     if i%2==1:
#         result+=word[i]

# print(result)
#this code can print string in reverse order by wrting the result variable on right side of ch and if written on left side it print the string as it is
# text="data"
# result=""
# for ch in text:
#     result=ch +result

# print(result)

#counting non vowels 
# word="machine"
# count=0
# for ch in word:
#     if ch not in "aeiouAEIOU":
#         count+=1

# print(count)

# text="AI"
# result=""
# for i in range(4):
#     result=result+text

# print(len(result))
# print(chr(128522))  # emoji
# print("\N{face with tears of joy}")

#fuctions important
# def function_name():
#. . .#defination
#code  reusability
#fuction defination :-parameter 
#function call :-argument
# concepts positional arguments

# def greet(name):
#     print("hello",name)
# greet("AK")

# def show(name,age):
#     print("Name",name)
#     print("AGE IS",age)

# show("Raj",22)



#keyworded arguments 

#it is not positional dependent
# def show(name,age):
#     print("Name",name)
#     print("Age",age)
# show(age=20,name="akash")
#return keyword
# def show(a,b):
#     return a+b

# s=show(2,3)
# print(s)



#quiiz
# def greet():
#     print("hello")

# greet()
# def add(a,b):
#     sum=a+b
#     print(sum)

#add(20,30)

# def square(n):
#     sq=n*n
#     print(sq)

# square(5)

# def square(n):
#     return n*n
# print(square(5))

# count=1
# while count<=10:
#     print(count*count)
#     count+=1
    
# def multi(a,b):
#     mul=a*b
#     return a*b
# print(multi(5,4))


#palindrome no
# no1=input("enter the number :-")
# no2 = no1[ : : -1]
# if no2 == no1:
#     print("Pal")
# else:
#     print("Not")


# def cal_sum(a,b):
#     mul=a*b
#     return mul
# print(cal_sum(2,4))

# def show():
#     print("hello")
# show()
# def show(name,age):
#     print("name is",name)
#     print("age is",age)

# show("tanishk",99)
# def show(name="raj"):
#     print(name)
# show()

# def show(name,age):
#     print("name is",name)
#     print("age is",age)


# show(age=20,name="hi")

# def check(num):
#     if num%2==0:
#         print("even")
#     else:
#         print("odd")

# check(15)


# def total(numbers):
#     s=0
#     for n in numbers:
#         s+=n
#     return s
# print(total([5,10,15]))

#dictionary
# student={
#     "name": "rahul",
#     "cgpa":9.5,
#     "city": "chennai",
#     "age": 22
#  }


# print(student["name"])
# print(student["cgpa"])
# student["age"]=25
# print(student["age"])

# sum=0
# for i in range(1,101,1):
#     if i%15==0:
#         sum+=i
# print(sum)

# n=int(input("enter the number"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()


#functons and recursion
# def cal_avg(a,b,c):
#     print("avg is",(a+b+c)/3)

# cal_avg(5,6,1)

# def avg():
#     a=int(input("enter the  number :-"))
#     c=int(input("enter the  number :-"))
#     b=int(input("enter the  number :-"))
#     avg=(a+b+c)/3
#     print(avg)
# avg() fuction call
# avg()

# def hi_call():
#     nam=input("enter the name :-")
#     print("good day")
# hi_call()
# def goodday(name,ending):
#     print("good day,"+name)
#     print(ending)
# goodday("harry","thankyou")
# goodday("rohan","thankyou")

# def cal_n():
#     n=int(input("enter the value :-"))
#     fact=1
#     for  i in range(1,n+1):
#         fact*=i
#     print(fact)
# cal_n()
#recurison
#fuction who call itself
# factorial(5)=5x4x3x2x1

# def cal_max(a,b,c):
#     if a>b and a>c:
#         print("max is",a)
#     elif b>c and b>a:
#         print("max is",b)
#     elif c>a and c>b:
#         print("max is",c)


# cal_max(1,2,3)




# def cal_tem(cel):
#     far=cel*(9/5)+32
#     print("the celuisus to fahrenhit is",far)
#     return far



# cal_tem(1)


# def cal_sum(n):
#     if n==1:
#         return 1
#     return cal_sum(n-1)+n
    
# print(cal_sum(5))
# count=3
# while count>=1:
#     print("*"*count)
#     count-=1

# def pattern(n):
#     if n==0:
#         return 
#     print("*"*n)
#     pattern(n-1)
# print(pattern(3))

# def inch_to_centimeter(n):
#     if n==0:
#         return
#     centi=n*2.54
#     return centi
# print("value from inch to centimeter is",inch_to_centimeter(6))

# def cal_table(n):
#     for i in range(1,11):
#         print(f"{n}x{i}={n*i}")

# cal_table(5)
### file I/O
### HOW TO READ A FILE:
# f=open("File.txt","r")
# data=f.read()
# print(data)
# f.close()

### HOW WRITE IN A FILE
# st="hey tanishk"
# f=open("myfile.txt","w")
# f.write(st)
# f.close()
#### MORE FILE FUCTIONS

# f=open("File.txt","r")
# lines=f.readlines()
# print(lines,type(lines))
# f.close()

# f=open("File.txt","r")
# line1=f.readline()
# print(line1,type(line1))
# line2=f.readline()
# print(line2,type(line2))
# line3=f.readline()
# print(line3,type(line3))
# f.close()

# line=f.readline()
# while (line!=""):
#     print(line)
#     line=f.readline()

# f.close


# append
# s="hi jay"
# f=open("File.txt","a")
# f.write(s)
# f.close()


# with open("File.txt") as f:
#     print(f.read())

# f=open("poem.txt","r")
# data=f.read()
# if ("twinkle" in data):
#     print("true")
# else:
#     print("no")
# f.close()

# n=int(input("enter the number :-"))
# temp=n
# s=0
# while n>0:
#     digit=n%10
#     s+=(digit)**3
#     n//=10
# if s==temp:
#     print("it is a armsstrong number")
# else:
#     print("not a armsstrong number")

        
# N=input("enter the string:-")
# r=""
# for i in range(len(N)):
#     if i%3!=0:        
#         r+=N[i]
# print(r)
##############continuving pw lectures
# def check(n):

#     if n%2==0:
#         return "even"
#     else:
#         return "odd"
# print(check(15))
# def greet(name):
#     print("Hello",name,"sir")
# greet("tanishk")
# def total(numbers):
#     s=0
#     for n in numbers:
#         s+=n
#     return s
# print(total([5,10,15]))
# def display():
#     return "python"
# print(display())

# def fun(a,b):
#     if a>b:
#         print("a is max")
#     elif b>a:
#         print("b is max")
#     else:
#         print(" a==b")

# fun(12,35)

######dictionary############
# student={
#     "name": "tanishk",
#     "age" : 22,
#     "CGPA": 91.5,
#     "city" :  "SHIRDHI"
# }
# print(student["name"])
# print(student["CGPA"])
# student["age"]=25
# print(student["age"])
# how to add data in dict
# student["state"]="maharashtra"
# print(student)     ###state is added
# print(student.get("age1")) ###no error will be given instead it returns none
# print(student.pop("city"))
# print(student)
########loops in dict###########
# for i in student.keys() :
#     print(i)         ###gives all keys 

# for i in student.values():
#     print(i)
# for i in student.keys():
#     print(student[i])  ###it also returns all values of dictionary


# for elem in student.items():
#     print(elem)     ###gives key value pair in tuples


# print(len(student))
# quiz
# s={
#     "maths":99,
#     "chemistry":99,
#     "biology":99
# }
# total=0
# for i in s.keys():
#     total+=s[i]
# print("total marks has is :-",total)
# cart={
#     "milk":2,
#     "bread":1
# }

# cart["eggs"]=2
# print(len(cart))

# employee={
#     "salary":50000
# }

# employee["salary"]+=10000

# print(employee["salary"])  ###salary=60000

# student={
#     "name":"rahul",
#     "age":22
# }

# student["city"]="nagar"
# student["age"]+=1
# print(student)



# s={
#     "maths":99,
#     "chemistry":99,
#     "biology":99
# }
# total=0
# for i in s.keys():
#     total+=s[i]
# print("total marks has is :-",total)
# print("percentage of student is",total/len(s))


# employee={
#     "salary":50000
# }

# employee["salary"]=employee["salary"]*1.10

# print(employee["salary"])  

# data={
#     "A": 10,
#     "B": 20,
#     "C": 30
# }

# count=0
# for i in data.keys():
#     if data[i]>15:
#         count+=1

# print(count)
#lecture 14
# student={
#     "math": 80,
#     "science": 90,
#     "english": 85
# }
# count=0
# for i in student.keys():
#     if student[i]>=85:
#         count+=1
# print(f"the total number of student having marks greater than 85 are {count}")
    
# person={
#     "name":"amit",
#     "age": 25
# }
# person.pop("age")
# person["age"]=30
# print(person)

# marks={
#     "maths":90,
#     "science":80,
#     "english":70
# }
# total=0
# for i in marks.keys():
#     if marks[i]>=80:
#         total+=marks[i]

# print(total)
# student={
#     "math": 95,
#     "science":85
# }
# for i in student:
#     print(i,student[i]//10)
### if i write student or student.keys() it will print only the keys only in for loop or while loop
# student={
#     "math":90,
#     "science": 80
# }
# student["total"]=0
# for i in student:
#     if i!="total":
#         student["total"]+=student[i]
    
# print(student["total"])
#####tuple######
# b=()
# it is an empty tuple
# len(b)=0
# traveriing the tuples
# tup=(1,2,3,4)
# n=len(tup)

# for i in range(n):
#     print(tup[i],end=",")
# num=(1,2,3)
# print(sum(num))
# print(num.count(3))
# print(num.index(2))

#####unpacking#####
# student=("raj",9.9,24)
# name,cgpa,age=student
# print(name)
# print(cgpa)
# print(age)
# print(name,cgpa,age)

# def show():
#     return 2,3
# a=show()
# print(a)   ##ouput =(2,3)

# t=(5)
# print(type(t)) ## class int
# t=(5,)
# print(type(t))  ##calss tuple
# numbers=(5,10,15,20)
# total=0
# for num in numbers:
#     if num%10==0:

#         total+=num

# print(total)
# marks=(80,90,70,100)
# highest=marks[0]
# for i in marks:
#     if i>highest:
#         highest=i

# print(highest)
# numbers=(2,4,6)
# result=1
# for num in numbers:
#     result*=num
# print(result+ len(numbers))
# values=(5,10,15,20)
# total=0
# for val in values:
#     if val%5==0:
#         total+=val//5
# print(total)


# j=("red","blue","green")
# for i in j:
#     print(i[0],end=" ")


# marks=(80,90,95)
# bonus=()
# for i in marks:
#     bonus+=(i+5,)

# print(bonus)


# k=[1,2,3,4]
# for i in range(len(k)):
#     k[i]+=5
# print(k)

# fruits=("Apple","Banana","Mango")
# for j in fruits:
#     if "a" in j:
#         print(j)   #o==Banana and Mango
                                 
# prices=(100,200,150)
# dicount=()
# for j in prices:
#     dicount+=(j-20,)
# print(sum(dicount))

# tuple1=(1,2)
# tuple2=(3,4)
# tuple3=tuple1+tuple2
# print(tuple3*2)

# data=(2,4,6,8)
# count=0
# for j in data:
#     if j%4==0:
#         count+=1
# print(f"total number  in tuple tha are divisible by 4 are :- {count}")
##quiz###
# numbers=(10,15,20,25)
# result=()
# for i in numbers:
#     if i%10==0:
#         result+=(i//2,)
# print(result)  o==(5,10)
# print(f" elmenets in tuple that are divisible by 10 and thier sum when divided by 2 is :-{sum(result)}")

# text="Programming"
# count=0
# for ch in text:
#     if  ch.lower() in "aieou":
#        count+=1
# print(f"the total number of vowels present in sentece is:-{count}")
# marks=[80,90,75]
# def average(n):
#     return sum(n)/len(n)
# print(average(marks))
# numbers=[3,5,7,8,10]
# count=0
# for i in numbers:
#     if i%2==0:
#         continue
#     count+=1
# print(count)  #this code will skip the even int and only count the odd numbers


# names=["amit","rahul","riya","neha"]
# largest=""
# for j in names:
#     if len(j)>len(largest):
#         largest=j
# print(largest)


# numbers=[5,10,15,20]
# result=[]
# for n in numbers:
#     if n>10:
#         result.append(n)
# print(result)


# text="banana"
# count={}
# for ch in text:
#     if ch not in count:
#         count[ch]=1
#     else:
#         count[ch]+=1
# print(count["a"])       #means this code counts how many times does a charater appers

# numbers=(5,10,15)
# result=0
# for n in numbers:
#     result+=n
# print(result//len(numbers))

# student={
#     "math":80,
#     "science":90
# }
# student["english"]=95
# total=0
# for sub in student:
#     total+=student[sub]
# print(f"sum of all marks is:- {total} ")

# def fun():
#     n=input("enter the string:-")
#     return n[::-1]
# print(fun())

# n="tanishk"
# print(n[4:1:-1])    by this we can print elemets in backword o==sin

# numbers=[1,2,3,4]
# result=[]

# for i in numbers:
#     if i%2==0:
#         result.append(i**2)

# print(result)

# marks={
#     "A": 50,
#     "B": 60,
#     "C":70
# }

# high=0
# for i in marks:
#     if marks[i]>high:
#         high=marks[i]

# print(high)

# def fun(values):
#     total=0
#     for v in values:
#         if v%2==0:
#             total+=v
#     return total
# numbers=[5,8,12,7,10]
# print(fun(numbers))

##############lecture 16###########
# student={
#     "math":80,
#     "science":90,
#     "english":85
# }
# sub=[]
# count=0
# for i in student:
#     if student[i]>=85:
#         sub.append(v)

# print(sub)

# names=["rahul","amit","neha","riya"]
# answer=""
# for i in names:
#     if len(i)==4:
#         answer+=i[-1]

# print(answer)

# numbers=(10,15,20,25)
# result=()
# for i in numbers:
#     if i%5==0:
#         result+=(i//5,)

# print(result)


# values={2,4,6,8}
# total=0
# for i in values:
#     total+=i
# print(total/len(values))

# num=[3,6,9]
# new=[]
# for i in num:
#     new.append(i**2)
# print(max(new))




































