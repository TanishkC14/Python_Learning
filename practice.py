


# import random
# random_integer=random.randint(1,100)
# print(f"RANDOM INTEGER : {random_integer}")
# a=float(input("enter the kilometer covered:-"))
# b=a*0.625
# print("the covered by the person is =",b)

# a=float(input("enter the number:-"))
# b=float(input("enter the number:-"))
# c=float(input("enter the number :-"))
# if a>b or a>c:
#     print("maximum value between these three is a")
# elif b>c:
#     print("maximum value between these three is b ")
# else:
#     print("maximum is c")

# a=int(input("enter the value :-"))
# if a%2==0:
#     print("EVEN")
# else:
#     print("ODD")
# a=int(input("enter the number:-"))
# if a>0:
#     print("POSITIVE")
# elif a<0:
#     print("NEGATIVE")
# else:
#     print(0)

# a=int(input("enter the number of students in class 1 ="))
# b=int(input("enter the number ofstudents in class 2 ="))
# c=int(input("enter the number of students in class 3 ="))
# c1=a//2
# c2=b//2
# c3=c//2
# print("required number of chairs for: \n class1 ",c1,"\n class 2",c2,"\n class 3 ",c3)
 
# y=int(input("enter the year :-"))
# if (y%4==0 and y%100!=0) or (y%400==0) :
#     print("y is a leap year ")
# else:
#     print("y is not a leap year")
# name="tanishk"
# age=23
# price=25.99
# print(name,age,price)














# str_1="hi my name is  tanishk"
# z=True
# f=False
# g=2
# e=23.4
# n=None
# print(type(z))
# print(type(f))
# print(type(str_1))
# print(type(g))
# print(type(e))
# print(type(n))
#aritmetic operation
# a=2
# b=5
# print(a+b,a-b,a/b,a*b,a**b,a%b)
#relation operation
# a=50
# b=30
# print(a==b)
# print(a!=b)
# print(a>=b)
# print(a>b)
# print(a<b)
# print(a<=b)

#assingment operation
# num=10
# #num+=10
# # print("the new value of num is",num)
# num**=2
# print(num)


#logical operator
# val1=True
# val2=False
# print("and operator",val1 and val2)
# print("or operator",val1 or val2)
# a=input("enter your name :-")
# b=float(input("enter the number"))

# str1="hi my name is tanishk"
# # print(len(str1))
# #indexing and slicing
# # print(str1[-1])
# print(str1[0:len(str1)])
# print(str1[:6])

# print(str1.endswith("hk"))
# print(str1.capitalize())
# print(str1.replace("h","e"))


# age=int(input("enter the your age"))
# if age>=18:
#     print("he can drive the car")
# else:
#     print("cannot drive")


# list=[1,2,56,34,78,90]
# # print(list)
# print(len(list))
# print(list[ -4:-1])
# list[0]="tanishk"
# print(list)
# list.append("akash")
# print(list)
# list.sort()
# print(list)
# list.sort(reverse=True)
# print(list)
# list.reverse()
# print(list)
# list.remove(1)
# print(list)
# list.insert(2,67)
# print(list)
# # list.pop(5)
# print(list)

# tup=(1,34,56,23,78)
# # print(len(tup))
# # print(tup.index(34))
# # print(tup.count(56)


# dict={
#     "name" : "tanishk" ,
#     " marks" : 98 ,
#     12.45 : 12

# print(dict)
# print(type(dict))

# print(dict["name"])


# dict={
#     "student" : "rahul kumar",
#     "subjects" : {
#         "physics " : 89 ,
#         "chem" : 90,
#         "maths" : 95

#     }

#     }


# print(dict["subjects"]["chem"])

# dict["student"]="name"
# print(dict)

# print(dict.keys())
# print(dict.values())
# print(dict.clear())
# c={1,2,2,2,3,4}
# print(len(c))
# c.add(7)
# print(c)

# c.remove(2)
# print(c)

# c.clear()
# print(c)
# c.pop()
# print(c)

# null_set=set()
# null_set.add(1)
# print(null_set)
# null_set.remove(1)
# print(null_set)

# count=1
# while count<=5:
#     print("hello")
#     count+=1
# print(count)

# i=1
# while i<=5:
#     print(i)
#     i+=1
#print("loop ended")
# i=1
# while i<=100:
#     print("no",i)
#     i+=1
# print(i)
# i=100
# while i>=1:
#     print(i)
#     i-=1

# n=int(input("enter the number :-"))
# i=1
# while i<=10:
#     print(i*n)
#     i+=1
    
# list=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while idx<len(list):
#     print(list[idx])
#     idx+=1

# x=36
# tup=(1,4,9,16,25,36,49,64,81,100)
# i=0
# while i<len(tup):
#     if (tup[i]==x):
#         print("found the number at",i)
#     i+=1

# count=1
# while count<=5:
#     print(count)
#     if count==3:
#         break
    
#     count+=1

# i=0
# while i<=10:
#     if (i%2==0):
#         i+=1
        
#         continue
#     print(i)
#     i+=1
# i=1
# while i<=5:
#     print(i)
#     if(i==3):
#         break
#     i+=1
    
# i=1
# while i<=5:
    
#     if (i==3):
#         i+=1
#         continue
    
#     print(i)
#     i+=1

# list=[1,2,3,4,5]

# for el in list:
#     print(el)

# for el in range(0,6,1):
#     if el==3:
#         continue
#     print(el)

# for el in range(0,6,1):
#     print(el)

#     if el==3:
#         break
    
# str1="apnacollege"
# for el in str1:
#     if el=='o':
#         print("o found ")
#         break
#     print(el)
# else:
#     print("loop end")

# list=[1,4,9,16,25,36,49,64,81,100]
# for el in list:
#     print(el)
# x=36
# tup=(1,4,9,16,25,36,49,64,81,100)
# idx=0
# for el in tup:
#     if x==el:
#         print("number found at idx",idx)
        
    
#     idx+=1
# for el in range(5):
#     print(el)


# for el in range(2,101,2):
#     print(el)

# for i in range(1,101,1):
#     print(i)

# # n=int(input("enter the number:-"))
# # for i in range(1,11,1):
# #     print(n*i)


# n=int(input("enter the number:-"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)

# n=int(input("enter the number:-"))
# x=1
# for i in range(1,n+1):
#     x*=i
# print(x)




# def cal_sum(a,b):
#     sum=a+b
#     print(sum)
#     return sum
# cal_sum(2,10)




# def call_hello():
#     print("hello")


# call_hello()


# def cal_avg(a,b,c):
#     avg=(a+b+c)/3
#     print(avg)
#     return avg

# cal_avg(1,2,3)


# print("apna college",end=" ")
# print("akash")

# def cal_l1(z):
#     print(len(z))
#     return len(z)

# cal_l1("this my string")

# list=[1,2,34,5]

# def cal_l1(list):
#     for el in list:
#         print(el)
        

# cal_l1(list)

# def cal_l2(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)

# cal_l2(5)

# def cal_u(usd):
#     inr=usd*95
#     print(inr)

# cal_u(5)
# def show(n):
#     if n==0:
#         return
#     print(n)
#     show(n-1)


# show(5)
# def fact(n):
#     if (n==0 or n==1):
#         return 1
    
# def calc_sum(n):
#     if (n==0):
#         return 0
#     return calc_sum(n-1)+ n
# print(calc_sum(5))
# import random
# rn=random.randint(0,100)
# print(rn)
# a=float(input("enter the kilometer travel :-"))
# b=0.62137*a
# print("the miles travel is :-",b)
# a=int(input("enter the number of student:-"))
# b=int(input("enter the number of student:-"))
# c=int(input("enter the number of student:-"))
# x=a/2
# y=(b+1)/2
# z=c/2
# print("the total or minimun desk requierd are :-",x+y+z)

# h=float(input("enter the hour :-"))
# m=float(input("enter the minutes :-"))
# s=float(input("enter the second:-"))
# x=h*30
# y=m*(0.5)
# z=s*(1/120)
# print("the total degree covered is :-",x+y+z)
# n=int(input("enter the number:-"))
# for i in range(1,n):
#     print(i)
# n=int(input("enter the number :-"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)

# for i in range (100,-1,-1):
#     print(i)


# count=1
# while count<=5:
#     print("hello")
#     count+=1

# print(count)

# count=100
# while count>=1:
#     print(count)
#     count-=1
# count=1
# while count<=100:
#     print(count)
#     count+=1

# count=1
# while count<=5:
#     print(count)
#     if (count==3):
#         break
#     count+=1

# count=1
# while count<=5:
#     if count==3:
#         count+=1
#         continue
    
#     print(count)
#     count+=1

# count=100
# while count>=1:
#     print(count)
#     count-=1



# list=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while idx<len(list):
#     print(list[idx],end=",")
#     idx+=1




# def cal_sum(a,b):
#     sum=a+b
#     return sum

# print(cal_sum(4,200))




# def cal_sum(a=2,b=2):
#     sum=a*b
#     return sum

# print(cal_sum(4,10))


# def cal_fact(n):
#     fact=1
#     for el in range(1,n+1):
#         fact*=el
#     print(fact)
    
    
# (cal_fact(10))



# def cal_usd(usd):
#     inr=usd*95
#     print(inr)


# cal_usd(10)



# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)

# show(5)

# def show(n):
#     if (n==0):
#         return
#     else:
#         n+show(n-1)


# show(5)
# n=int(input("enter the number :-"))
# if (n%4==0 or n%400==0) and n%100!=0:
#     print("the leap year is:-",n)
# else:
#     print("not a leap year")
# y=int(input("enter the year :-"))
# m=int(input("enter the month :-"))
# d=int(input("enter the day :-"))
# if m in range(1,12,2) and d in range(1,32):
#     print("the date is :-",d,m,y,sep="/")
# elif m==2 and d==28:
#     print("the date is :-",d,m,y,sep="/")
# elif (y%4==0 or y%400==0) and y%100!=0:
#     print("this is a leap year and date is :-",d,m,y,sep="/")
# else:
#     print("date is invalid")



# import math
# b=float(input("enter the value :- "))
# a=float(input('enter the value :-'))
# c=float(input('enter the value :-'))
# s=b*b-4*a*c
# x=math.sqrt(s)

# r1=(-b+x)/2*a
# r2=(-b-x)/2*a
# if s<0 :
#     print("roots are imaginary",r1,r2)
# elif s>0:
#     print("roots are real and distinct :-",r1,r2)
# elif s==0:
#     print("roots are real and equal :-",r1,r2)
# elif a==0:
#     print("not a quadratic equation") # galat ho gaya


# print(r1,r2)
# :
    
    
# str1="my name is tanishk"
# for i in str1:
#     print(i)
#     i=="y"
#     break
# str1=input("enter the string :-")
# for i in str1:
#     if i%3==0
# n=int(input("enter the number of students :-"))
# k=int(input("enter the number of apples :-"))
# print("number of apple each student get=",k//n)
# print("no of apple in basket=",k%n)

# print("hi")
# prit(23)
# print(a+b,a-b,a*b,a**b,a/b,a%b)
# a=50
# b=3
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)
# a=float("5")
# b=5
# sum=a+b
# print(sum)
# str1="tanishk"
# # print(str1.endswith("hk"))
# # print(str1.capitalize())
# # print(str1.replace("a","j"))
# print(str1.find("a"))
# print(str1.count("a"))

# list=[1,34,5,2,3,7,98,]
# print(len(list))
# print(list[-1])
# list.append(4)
# print(list)
# list.sort()
# print(list)
# list.sort(reverse=True)
# print(list)
# list.reverse()
# print(list)
# list.insert(2,3)
# print(list)
# list.remove(34)
# print(list)
# list.pop(3)
# print(list)
# list[1]="hi"
# print(list)
# tup=(1,3,56,78,56,56)
# print(tup.index(56))
# print(tup.count(56))
# dict={
#     "name" : "tanishk",
#     "age" : 19 ,
#     12 : "hi"
# }

# print(dict)
# print(dict["name"])
# dict["name"]="akash"
# print(dict["name"])
# print(dict.keys())
# print(dict.values())
# print(dict.items())
# print(dict["name"])
# print(dict.get("name2"))
# num={1,3,4,5,5,6,7}
# # num.add(10)
# print(num)
# num.remove(5)
# print(num)
# print(num.clear())
# num.pop()
# print(num)
# c1=set()
# s1={1,2,3}
# s2={3,4,5}
#  print(s1.intersection(s2))
# print(s1.union(s2))

# count=1
# while count<=100:
#     print(count)
#     count+=1

# count=100
# while count>=1:
#     print(count)
#     count-=1



# n=int(input("enter the number :-"))
# i=1
# while i<=10:
#     print(i*n)
#     i+=1
# x=36
# list=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while idx<len(list):
#     if (list[idx]==x):
#         print("the number x is at idx",idx)
#     idx+=1


# n=int(input("enter the number :-"))
# for el in range(1,11,1):
#     print(el*n)

# list=[1,4,9,16,25,36,49,64,81,100]
# for el in list:
#     print(el,end=",")

# x=36
# idx=0
# tup=(1,4,9,16,25,36,49,64,81,100)
# for el in tup:
#     if tup[idx]==x:
#         print("the number x is at index",idx)
#     idx+=1

# count=1
# while count<=5:
#     print(count)
#     if count==3:
#         break
#     count+=1

# count=1
# while count<=10:
#     if count==3:
#         count+=1
#         continue
#     print(count)
#     count+=1


# for el in range(1,6):
#     print(el)
#     if el==3:
#         break

# for el in range(1,6):
#     if el==3:
#         continue
#     print(el)

# for el in range(10):
#     pass

# def cal_sum(a,b):
#     sum=a+b
#     return sum


# print(cal_sum(2,3))

# def cal_hello():
#     print("hello")


# cal_hello()


# def cal_j(list):
#     print(len(list))
#     return len(list)


# cal_j("hi my name is tanishk")

# def cal_g(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
# cal_g(5)


# def cal(usd):
#     inr=96*usd
#     print(inr)


# cal(9)

# def show(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return show(n-1)*n
# print(show(100))

# x=8
# y=9
# c=x
# x=y
# y=c
# print('x is',x)
# print('y is',y)

# a=float(input("enter the value of miles:-"))
# b=0.621*a
# print("the km to miles :-",b)

# a=int(input("enter the number :-"))
# b=int(input("enter the number :-"))
# if a>b:
#     print('a is grater than b')
# else:
#     print('b is greater than a')

# a=int(input("enter the number:-"))
# if a%2==0:
#     print("even")
# else:
#     print("odd")
# a=int(input("enter the no of students :-"))
# b=int(input("enter the no of students :-"))
# c=int(input("enter the no of students :-"))
# x=(a+1)//2
# y=(b+1)//2
# z=(c+1)//2
# print('total desks req is',x+y+z)

# a=int(input("enter the hour :-"))
# b=int(input("enter the min :-"))
# c=int(input("enter the sec :-"))
# x=a*30
# y=b*(1/2)
# z=c*(1/120)
# print("the total degree is",x+y+z)
# x1,y1=int(input("enter the vertices x1,y1:-"))
# x2,y2=int(input('enter the vertices x2,y2 :-'))
# x3,y3=int(input('enter the vertices x3,y3 :-'))
# a=int(input('enter the year :-'))
# if (a%4==0 or a%400) and a%100!=0:
#     print("it is a leap year")
# else:
#     print("not a leap year")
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
# n=int(input("enter the number :-"))
# if n%2!=0 :
#     print("prime number")
# elif n==2:
#     print("even prime number")

# current=None
# current_length=0
# max_length=0
# while True:
#     number=int(input("enter the number :-"))
#     if number==0:
#         break
#     if number==current:
#         current_length+=1
#     else:
#         current=number
#         current_length=1
#     if current_length>max_length:
#         max_length=current_length
#         print("max",max_length)

# a=int(input("enter hr :-"))
# b=int(input("enter min:-"))
# c=int(input("enter the sec :-"))
# x=int(input("enter hr :-"))
# y=int(input("enter min :-"))
# z=int(input("enter sec :-"))
# j=3600*a
# l=60*b
# u=3600*x
# t=60*y
# print("the diff is",(j+l+c)-(u+t+z))

# import random

# arrival=random.randint(1,60)
# service_time=random.randint(2,10)
# print("exit time of customer is",arrival+service_time)
# for i in range(5):
#     print("hello")  it will print 5 times because starting with 0,1,2,3,4,5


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

# n=float(input("enter the number :-"))
# z=float(input("enter he nubmer :-"))
# rem=n%z
# print(f"the remainder of following numbers is {rem}")
# letter='''
#     dear <|name|>
#     You are selected!
#     <|date|>
#     '''

# print(letter.replace("<|name|>","tanishk").replace("<|date|>","24 june 2029"))
# list=[]
# f1=input("enter the fruit name :-")
# list.append(f1)

# f2=input("enter the fruit name :-")
# list.append(f2)
# f3=input("enter the fruit name :-")
# list.append(f3)
# f4=input("enter the fruit name :-")
# list.append(f4)
# f5=input("enter the fruit name :-")
# list.append(f5)
# f6=input("enter the fruit name :-")
# list.append(f6)
# f7=input("enter the fruit name :-")
# list.append(f7)

# print(list)
# a=[]
# stu1=int(input("enter your marks:-"))
# a.append(stu1)
# stu2=int(input("enter your marks:-"))
# a.append(stu2)
# stu3=int(input("enter your marks:-"))
# a.append(stu3)
# stu4=int(input("enter your marks:-"))
# a.append(stu4)
# stu5=int(input("enter your marks:-"))
# a.append(stu5)
# stu6=int(input("enter your marks:-"))
# a.append(stu6)

# a.sort()
# print(a)

# a=(7,0,8,0,0,9)
# print(a.count(0))




# a=int(input("enter the number"))
# # for i in range(1,a+1):

# if((a**2)%100==a):
#      print("yes the no is automorphic")
# else:
#     print("no number is not a automorphic")

# a=int(input("enter the number :-"))
# c=a**2
# d=str(a)
# b=str(c)
# if b[-len(d):]==d:
#     print("the number is automorphic")
# else:
#     print("not a automorphic no")
#string is not equal to int so coverted it to string frist

# a=int(input("enter the number:-"))
# s=0
# for i in range(1,a):
#     if a%i==0 :
#         s+=i
# if s==a:
#     print("perfect number")
# else:
#     print("not a perfect number")     
# a=int(input("enter the pass:-")) 
# num=1234
# count=5
# while count>=1:
#     if a==num:
#         print("password is correct")
#         break
#     else:
#         print("password is incorrect")
#         count-=1
#         if count>0:
#             a=int(input("try again"))
#         else:
#             print("all atttempts are over")    
# dict={
#     "madad": "help",
#     "kursi": "chair",
#     "billi": "cat" 
# }
# a=input("enter the meaning of words you want:-")    
# print(dict[a])





