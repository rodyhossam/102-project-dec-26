L1=[1,2,3,4,5,6,7,8,9]
# for i in L1:
#     if (i%2==0):
#         print("even number",i)

# l2=[]       
# for i in L1:
#     if (i%2!=0):
#         print("odd number",i)
#         l2.append(i)
# print("L2=",l2)
L1=[7,5,3,2,3,4,5,6,8,0,0]
# count=0
# L3=[]
# for i in L1:
    
#     if (L1.count(i)==1):
#         count+=1
#         L3.append(i)

# print(L3,"number of values",count)

# total=sum(L1)
# print(total)


# zero=0
# pos=0
# neg=0
# for i in L1:
#     if (L1[i]<0):
#         zero+=1
#     elif (L1[i]>0):
#         pos+=1
#     else:
#         neg+=1

# print("negative=",neg,"positive=",pos,"zero=",zero)

# L1=[1,7,2,3,4,5,6]
# smallest=L1[0]
# largest=L1[0]
# min=0
# for i in L1:
#       if (smallest>i):
#             smallest=i
        

#       if (largest<i):
#         largest=i


# print(smallest)
# print(largest)


   
   

# L1=[7,5,3,2,3,4,5,6,8,0,0]
# L3=[]
# for i in L1:
    
#     if (L1.count(i)==1):
#         L3.append(i)

# print(L3)




# l1 = [1, 7, 2, 3, 4, 5, 6, 7, 8]
# Number = int(input("Enter the number"))
# count = 0
# for x in l1:
#     if x == Number:
#         count += 1

# if count > 0:
#     print(count)
# else:
#     print("Does not exist")
    
    
    
    
l1 = [5, 9, 3]
l2 = [8, 2, 6]

largest = l1[0]
smallest = l2[0]
for x in l1:
    if x > largest:
        largest = x
for x in l2:
    if x < smallest:
        smallest = x

print("Sum =", largest + smallest)




# n = int(input("Number of students "))
# grades = []
# for i in range(n):
#     g = float(input("Grade of student " + str(i + 1) + ": "))
#     grades.append(g)

# print("Maximum:", max(grades))
# print("Minimum:", min(grades))
# print("Average:", sum(grades) / n)

# high = 0   
# mid = 0    
# low = 0    
# for g in grades:
#     if g >= 8:
#         high += 1
#     elif g >= 5:
#         mid += 1
#     else:
#         low += 1

# print("Between 8-10:", high)
# print("Between 5-7:", mid)
# print("Below 5:", low)



l4 = [5, 2, 9, 1, 7]

for i in range(len(l4) - 1):
    for j in range(len(l4) - 1 - i):
        if l4[j] > l4[j + 1]:
            l4[j], l4[j + 1] = l4[j + 1], l4[j]

print(l4)   





# L=[]
# for i in range (2):
#     x=int(input("please enter any number"))
#     L.append(x)
# print(L)



# for i in range (5,0,-1):
#     print("$"*i)



# L=[]
# for i in range(4,9,1):
#     x=int(input("please enterr"))
#     L.append(x)
    


    

        
    