# for loop
# 1.iterables 
# three python object a for loop can iterate over
# list=[1,2,3]
# string="python"
# tuple=(10,20,30)

# 2.string iteration
# x="python"
# for x in "python":
#  print(x)

#3.range function
# num=[1,2,3,4,5]
# range(5)
# 5,0,1,2,3,4,0

# 4.syntax meaning
# fruit=["apple","banana","mango"]
# for x in fruit:
#     print(x)

# 5.default increment
# 1 range(1,5)

# 6.range starts at 5, end before 10
# num=[5,6,7,8,9,10]
# for x in range(5,10):
#     print(x)

# 7.loop body identification
# indentation 
# num=[1,2,3]
# for i in range(3):
#     print(i)
# print("done")

# 8.pass statement
# pass is used as a placeholder when no action is needed yet
# to avoid syntax error 
# num={1,2,3,4,5}
# for i in range(5):
#     if i == 3:
#         pass

# 9.basic output
# name="Python"
# for x in range(3):
#     print("Hello")

# 10.index variable
# no, for loop handle indexing automatically
# while loop requires manual control
# num=[1,2,3]
# for i in range(3):
#     print(i)

# 11. step parameter 
# num=[2,21,2]
# for i in range(2,21,2):
#  print(i)

# 12.break statement
# num=[1,2,3,4,5]
# for i in[1,2,3,4,5]:
#     if i==3:
#         break
#     print(i)

# 13continue statement
# fruits=["apple","banans","mango"]
# for i in fruits:
#     if i=="banana":
#      continue
# print(i) 

# 14.loop flow difference 
# fruit=["mango","apple","banana"]
# for i in fruit:
#     if i=="banana":
#         break
#     print(i)
# fruit=["mango","apple","banana"]
# for i in fruit:
#     print(i)
#     if i== "banana":
#         break

# 15.else block in for loop
# when a loop ends because of break statement 
fruit=["mango","apple","banana"]
# for i in fruit:
#     if i =="banana":
#         break
#     else:
#         print("loop complete")

# 16.negative step
# num=[10,1,-2]
# for i in range(10,1,-2):
#  print(i)

# 17.nested loop
# outer loop=3 times , inner loop = 2 times = 6 time

# 18.list comparison
# numbers=[30,55,80,45,60]
# for i in numbers:
#     if i >50:
#         print("high")
#     else:
#         print("low")

# 19.range logic
# num=[10,5]
# for i in list(range(10,5)):
#     print(i)
# no error no values 

# 20.dictonary iteration
# for x in my_dict: x represents the key of dictionary
# my_dict = {"a","b"}
# for i in my_dict:
#     print(i)
# to get values=my_dict.values
# to get both=my_dict.items

# 21.for else searcch 
# the else block runs only if the loop finishes without break
# nums=[1,2,3,5,7]
# for i in nums:
#     if i==4:
#         print("found")
#     else:
#         print("not found")

# 22.nested dats
# adj=["red","big"]
# fruits={"apple","cherry"}
# for i in adj:
#     for x in fruit:
#         print(i,x)


        


    


