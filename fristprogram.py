
# n=int(input("enter number from 1 to N:-"))
# i=0
# j=1
# if n<1:
#     print("not possible")
# while j<=n:
#     j+=1
#     if j%3==0:
#         i+=1
# print(i)
######q27
# n=int(input("enter the number:-"))
# j=1
# while j<=n:
    
#     if j%3==0 and j%5==0:
#         print(j)
#     j+=1
 

# n=100
# for i in range(1,n+1):
#     if i%15==0:
#         print(i)
#######q28#######
# n=int(input("enter the number:-"))
# p=int(input("enter the power you want"))
# s=1
# for i in range(0,p+1):
#     if p==0:
#        s=1
#     elif i>=1:
#         s=s*n
# print(s)

#######q29#######
# n=int(input("enter the number:-"))
# sum=0
# j=1
# while j<=n:
#     if j%3!=0:
#         sum+=j
#     j+=1
# print(sum)

##########q30#####
# n=int(input("enter the number:-"))
# i=0
# while n>0:
#     d=n%10
#     n//=10
#     i+=1
# print(i)
######32#####
# n=int(input("enter the number:-"))
# sum=0
# while n>0:
#     d=n%10
#     sum+=d
#     n//=10

# print("sum is",sum)


# n=int(input("enter the number:-"))
# sum=0
# for i in str(abs(n)):
#     digit=n%10
#     sum+=digit
#     n//=10
# print(sum)


########33#########
# n=int(input("enter the number:-"))
# pro=1
# while n>0:
#     digit=n%10
#     pro*=digit
#     n//=10

# print(pro)

# n=int(input("enter the number:-"))
# pro=str(n)
# fac=1
# for i in range(len(pro)):
#     digit=n%10
#     fac*=digit
#     n//=10
# print(fac)

#########q34########
# n=int(input("enter  the number:-"))
# j=""
# while n>0:
#     digit=n%10
#     j+=str(digit)
#     n//=10
# print(f"reverse of the number is {j}")


###q35#######
# n=int(input("enter  the number:-"))
# j=""
# z=str(n)
# while n>0:
#     digit=n%10
#     j+=str(digit)
#     n//=10
# print(f"reverse of the number is {j}")

# if j==z:
#     print("palindrome")
# else:
#     print("not a palindrome")



###q36###
# n=int(input("enter the number:-"))
# z=""
# while n>0:
#     d=n%10
#     j=str(d)
#     n//=10
#     if z=="" or j>z:
#         z=j
                
# print(z)
        
########37######
# n=int(input("enter the number:-"))
# z=""
# while n>0:
#     d=n%10
#     j=str(d)
#     n//=10
#     if z=="" or z>j:
#         z=j
                
# print(z)
        

#m2 for 36 and 37
# n=int(input("enter the number:-"))
# l=0
# while n>0:
#     d=n%10
#     n//=10
#     if l>d:
#         l=d             


# print(l)
##this was for largest and for smallest l=9 and l<d is nedded to be done

##q38#####
# n=int(input("enter the number:-"))
# i=0
# j=0
# while n>0:
#     digit=n%10
#     n//=10
#     if digit%2==0:
#         i+=1
#     else:
#         j+=1
        
    
# print(f"total number of even digits are {i}")
# print(f"total number of odd digits are {j}")
######q39######
# n=int(input("enter the number:-"))
# j=int(input("entr the digit you want to count from above number:-"))
# i=0
# while n>0:
#     d=n%10
#     n//=10
#     if d==j:
#         i+=1

# print(i)

####q40####

# n=int(input("enter the number:-"))
# k=int(input("enter the number of digit:-"))
# sum=0
# j=n
# while n>0:
#     digit=n%10
#     sum+=digit**k
#     n//=10
# if j==sum:
#     print("armstrong number")
# else:
#     print("not armstrong number")
###m2#####
# n=int(input("enter the number:-"))
# k=n
# count=0
# sum=0
# j=n

# while k>0:
#     k//=10
#     count+=1

# while n>0:
#     digit=n%10
#     sum+=digit**count
#     n//=10
# if j==sum:
#     print("armstrong number")
# else:
#     print("not armstrong number")


###########q41########
# n=int(input("enter the number:-"))
# sum=0
# k=n
# while n>0:
#     d=n%10
#     fact=1
#     for i in range(1,d+1):
#         fact*=i
#     sum+=fact
#     n//=10
# if k==sum:
#     print("strong number")
# else:
#     print("not a strong number")


###42######
# n=int(input("enter the number:-"))
# sum=0
# j=n
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# if j==sum:
#     print("it is a perfect number")
# else:
#     print("not a perfect number")
###m2####
# n=int(input("enter the number:-"))
# sum=0
# j=1
# k=n
# while j<n:
#     if n%j==0:
#         sum+=j
#     j+=1
    
# if k==sum:
#     print("perfect number")
# else:
#     print("not a perfect number")

######q43######
# n=int(input("enter the number:-"))
# if n<=1:
#     print("not a prime number")
# else:
#     for   i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             print("not prime")
#             break
#         else:
#             ("prime number")
#             break
        


    

######q44#########    
# n=int(input("enter the number:-"))
# if n<=1:
#     print("not possbile as prime numbers start from 2")

# for i in range(2,n+1):
#     flag=0
#     for j in range(2,int(i**0.5)+1):
#         if i%j==0:
#             flag=1
#     if flag==0:
#         print(i)



##################################################
# n=int(input("enter the number:-"))
# p=int(input("enter the power you want:-"))
# s=1
# for i in range(1,p+1):
#     if p==0:
#         s=1
#     elif i>=1:
#         s=s*n
# print(s)
###################################################

###q46######
# n=input("enter the number:-")
# count=0
# for i in n:
#     count+=1

# print(f"the length of the string is {count}")

####q47#####
# n=input("enter the string:-")
# count=0
# z=0
# for i in n:
#     if i in "aieouAIEOU" :
#         count+=1
#     elif i not in "aieouAIEOU" :
#         z+=1

# print(f"the total number of vowels in string are {count}")
# print(f"the total number of consonants in string are {z}")

#########q48##########

# n=input("enter the string:-")
# j=0
# k=0
# l=0
# s="digits are not require"
# for i in n:
#     if i>="A" and i<="Z":
#         j+=1
#     elif i>='a' and i<="z":
#         k+=1
#     elif i.isdigit():
#         print(s)
#         break  
#     else:
#         l+=1
# print(f"the no of upper case {j}")
# print(f"the no of lower case {k}")
# print(f"the no of special chr case {j}")

#########q49##############
# n=input("enter the string:-")
# s=""
# for i in range(1,len(n)+1):
#     s+=n[-i]

# print(s)

########q50#########
# n=input("enter the string:-")
# s=n
# if n[::-1]==s:
#     print("is a palindrome")
# else:
#     print("not a palindrome")

########q51###########

# n=input("enter the string:-").split()
# s=" "
# j=0
# for i in range(len(n)):
#     if n[i]!=s:
#        j+=1
# print(j)   

##########q52##########
# n=input("enter the number:-")
# z=n.replace(" ","")
# print(z)

##########q53##########
# n=input("enter the string:-")
# a=input("enter the chr:-")
# count=0
# for i in range(len(n)):
#     if n[i] in a:
#         count+=1
# print(count)
    
##########q54##########
# n=input("enter the string")
# count=1
# for i in n:
#     if i.isalpha():
#         count+=1 



######q45###### 
#    EUCLID'S ALGORITHM
# a=int(input("enter the number:-"))
# b=int(input("enter the number:-"))
# while a!=0 and b!=0:
#     if a>b:
#         a,b=a-b,b
#     else:
#         a,b=a,b-a

# if a==0:
#     print(b)
# else:
#     print(a)




















############q56#############








































































##################q57##########
# n=input("enter the string:-")
# z="aieouAIEOU"
# k=n
# for i in range(len(n)):
#     if n[i]  in z:
#        k=k.replace(n[i],"*")
# print(k)
############q58###########

















##########q59###########
# n=input("enter the string:-").split()
# l=""
# for i in n:
#     if len(i)>len(l):
#         l=i
# print(l)

###############q60###########
# n=input("enter the string:-").split()
# count=0
# for i in n:
#     if i[0] in "AIEOUaieou":
#         count+=1
# print(count)    

#############q61###########
# n=[1,2,3,4,5]
# sum=0
# for i in n:
#     sum+=i
# print(sum)
##############q62###########
# n=[1,2,3,4]
# l=n[0]
# for i in n:
#     if i>l:
#         l=i
# print(l)


###m2##########
# n=[20,4,50,100,-99]
# n.sort()
# print(n[-1])

######m3########
# n=[20,4,50,100,-99]
# print(max(n))


##########q63#######
# n=[-1,0,2,-5,8,9,20]
# l=n[0]

# for i in n:
#     if i<l:
#         l=i

# print(l)
######m2######
# n=[-1,0,2,-5,8,9,20]
# print(min(n))

#########q64##########

    
























#######q66#########
# n=int(input("enter the number:-"))
# l=[]
# count=0
# count2=0
# for i in range(n):
#     a=int(input("enter the number:-"))
#     l.append(a)
# for i in l:
#     if i%2==0:
#         count+=1
#     else:
#         count2+=1

    
# print(f"the total number of even element are {count}")
# print(f"the total number of odd element are {count2}")

#######q67########
# n=int(input("enter the number of elements you want in list:-"))
# new=[]
# new1=[]
# for i in range(n):
#     a=int(input(f"enter the number {i+1}:-"))   by vivek
#     new.append(a)
# for j in new:
#     if j>0 or j==0:
#         new1.append(j)
    


# print(f"before positive integers list was as {new}")
# print(f"after postive  integers  {new1}")



#########q68#########
# n=int(input("enter the no of element you wnat  in list:-"))
# l=[]
# even=[]
# odd=[]
# for i in range(n):
#     a=int(input(f"enter the number {i+1} :"))
#     l.append(a)
# for i in l:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)


# print(f"even list {even}")
# print(f"odd list is {odd}")


#####q69######

# n=int(input("enter the no of element you wnat  in list:-"))
# l=[]
# new=[]
# for i in range(n):
#     a=int(input(f"enter the number {i+1} :"))
#     l.append(a)
# for j in l:
#     if j not in new:
#         new.append(j)

# print(f"the list after removing the duplicates is {new}")


##########q70#############
# n=int(input("enter the number fo element you want in your list:"))
# l=[]

# for i in range(n):
#     a=int(input("enter the integer you want:"))
#     l.append(a)

# for j in l:
#     print(f"the element {j} occurs {l.count(j)} times in the list")
    
#######note this is repeats the print statement make sure correct this


########q72##
l=[1,2,3,4]
k=[2,3] 
c=[]


for i in range(len(l)): 
    for j in range(len(k)):
        a = 0;   
        if(l[i]==k[j]):
            c.append(k[j]);
        else:
            print('Value of 1st' , l[i]);
            print('Value of 2nd', k[j]);

print(c);

print('###############################');


            
    































