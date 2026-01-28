# whilw loops
# 1.definition
# the main purpose of while loop is to repeat a block
# of code as long as a given conditoin is true

# 2. condition 
# zero time , while loop checks condition before running the loop body
# a=7
# while a > 5:
#  print(a)

# 3.syntax
# i=1
# while i < 5:
#  print(i)
#  i += 1

# 4.indexing 
# the while loop checks the variable in its condition
# the variable not defined python will raise error

# 5.infinite loops
# the [program is stopped manually]

# 6.comparision
#  not printed , the loops runs only for values less than 6

# 7.loop body
#  python use identation
# i=4
# while i < 5:
#     print(i)
#     i += 1

# 8.the else keyword
#  yes its execute,  
# the code inside the else block of a while loop execute only if the loop finishe
# without using break 

# 9.counter logic
# num=10
# while num >= 1:
#  print(num)
#  num-=1

# 10.boolean loops
# name="prapti"
# while True:
#  print("prapti")

# 11.the break statement
# the break sto immediately
# control moves outside the loop

# 12.the cintinue
# break= ends the loop completely
# continue=skips the current iteration and moves to the next one

# 13.flow control question 
# i=1
# while i <= 10:
#     if i == 5:
#      break
#     print(i)
#     i += 1

# 14.skipping values
# num=1
# while num <=5
#  if num == 3:
#     num +=1
#     continue
# print(num)
# # num +=1

# 15. the else trap
# no the else block does not execute if the loop ends with break
# i=1
# while i <= 5:
#     if i == 3:
#         break 
#     i += 1
# else:
#     print("loop finish")

# 16. input validation
# age= 0
# while age <=0:
#     age = int(input ("enter your age:"))
#     print("valid age", age)

# 17. logic check
# i=0
# while i< 6:
#  i += 1
#  if i == 4:
#   continue
# print(i)

# 18.update placement
# update at the start = skips initial value
# i = 0
# while i < 5:
#     i += 1
#     print(i)
# update at the end= print initial value
# i=0
# while i < 5:
#     print(i)
#     i += 1 

# 19.multiple conditions
# yes example using and = all conditions must be true 
# i = 1
# while i <= 10 and i != 5:
#     print(i)
#     i +=1
# using or= any one condition must be true
# i = 1
# while i < 3 or i == 5:
#     print(i)
#     i += 1

# .20 search pattern
# num= 1
# while num <=100:
#  if num % 7 == 0:
#   print("first number divisible by 7:", num)
#   break
# num += 1

# 21.nested while loop= outer loop runs 3 times, inner loop 2 time
# i=1
# while i <= 3:
#     x=1
#     while x <= 2:
#         print(i,x)
#         x += 1
#         i += 1

# 22.break in nested loops
# no, break stops only a loop in which it appears
# the outer loop continues normally
# i=1
# while i<=3:
#     x= 1
#     while x <= 3:
#         if x==2:
#             break
#         print(i,x)
#         x += 1
#         i += 1

# 23.continue placement % infinite loop
# i = 1
# while i <= 5:
#     if i == 3:
#         continue
#     i += 1
# when i == 3, continue skips i +=1 , so i never changes 
i=1
# while i<=5:
#     if i==3:
#      i += 1
#     continue
# print(i)
# i += 1

# 24.while - else with break
# else runs only if the loop ends normally 
# num=[10,20,30,40]
# i = 0
# while i< len(num):
#  if num[i]==30:
#     print("found")
#     break
#  i += 1
# else:
#     print("not found")

# 25.for loop , while loop
# num=[1,2,3,4,5,6,7,8,9,10,11]
# for i in range(1,11):
    # print(i)

# i= 1
# while i<=10:
#     print(i)
#     i+=1

# 26.flag variable
# .a flag variable is a boolean used to control a loop insted of break
# condition=True
# while condition:

# 27.sum of numbers from 1 to n
# n=10
# total=0
# i=1
# while i<= n:
#     total += 1
#     print("sum=", total)

# 28.memory performance
# number of interation is unknown
# data arrives continuously

# 29. management state
# pin="1234"
# attempts=3
# while attempts > 0:
#     pin = input("enter pin:")
#     if pin == pin:
#         print("access granted")
#         break
#     else:
#         attempts -=1
#         print("wrong pin")
# else:
#     print("account locked")

# 30.loop logic execution
# i=5
# while i< 10:
#     print("befor",i)
#     i =15
#     print("after",i)




    
        
  

 

    