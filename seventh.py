# file I/O in  python
# python can be used to preform operations on a file. (read and write data)
# types of all files
# 1.text files:.txt,.docx,.log etc.

# 2. binary files :.mp4,.mov,.png,.jpeg etc.


# all files are in bits 
# open, read & close file
# we have  to open a file before reading or writing

# f=open("file_name","mode")


# file_name means sample.txt or demo.docx etc
#  mode means r:read mode ,w:write mode
# data=f.read()


# f.close()

# f=open("demo.txt","r")

# data=f.read()
# print(data)
# print(type(data))
# f.close()
# f=open("demo.txt","r")
# line1=f.readline()
# line2=f.readline()
# print(line2)
# print(line1)
# f.close()

# f=open("demo.txt","w")
# # data=f.write("hi my name is tanishk")
# print(data)
# f.close()


# f=open("demo.txt","a")
# data=f.write("\n hi am tanishk")
# print(data)
# f.close()

# f=open("sample.txt","a")
# f.close()

# with open("demo.txt",'r') as f:
#     data=f.read()
#     print(data)

# with open("demo.txt","w") as f:
#     f.write("ajicha pg")



# import os


# os.remove("sample.txt")

f=open("pratice.txt", "w")
data=f.write("hi everyone\nwe are learning file I/O\nusing java.\ni like programming in java")
print(data)
f.close()































































