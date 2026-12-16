#grocery store Q6
# P1=float(input("please enter price of item number 1:  "))
# Q1=int(input("please enter number of item number one that was purchased:  "))
# P2=float(input("please enter price of item number 2:  "))
# Q2=int(input("please enter number of item number two that was purchased:  "))
# P3=float(input("please enter price of item number 3:  "))
# Q3=int(input("please enter number of item number three that was purchased:  "))

# Total_cost=(P1*Q1) + (P2+Q2)+(P3+Q3)
# print("Total_cost=",Total_cost)


#Q7
# n=float(input("""enter value of "n" """))
# m=float(input("""enter value of "m" """))
# a=float(input("""enter value of "a" """))
# result=(a**m)**(1/n)

# if n%2==0:
#     if (a**m)>=0:
#         print(result)
#     else:
#         print("under the root cant be negative")
# else:
#     print(result)


#q8
# name=(input("please enter your name"))
# ID=int(input("please enter your ID"))
# mark1=int(input("please enter mark 1"))
# mark2=int(input("please enter mark2"))
# mark3=int(input("please enter mark3"))
# sum_marks=mark1 + mark2+ mark3
# print (name)
# print(ID)
# print(sum_marks)

#q9
# num1=int(input("plesae enter first number:  "))
# num2=int(input("please enter second number:  "))
# num3=int(input("please enter third number:  "))
# print(num1+100)
# print(num2+100)
# print(num3+100)

#Q10 calculator
# num1=float(input("please enter the first number:  "))
# num2=float(input("please enter the second number:  "))
# print("submition")
# print(num1+num2)
# print("subtraction")
# print(num1-num2)
# print("multiplication")
# print(num1*num2)
# print("division")
# if num2==0:
#     print("denominator cant equal to zero")
# else:
#     print(num1/num2)
#     print("modules")
#     print(num1//num2)
#     print("remainder")
#     print(num1%num2)
# print("powers")
# print(num1**num2)
# print(num2**num1)

#Q11
# number_of_days=int(input("please enter nuber of days to calculate average temperature"))
# if number_of_days==1:
#     T1=float(input("please enter tempreture on the first day"))
#     print("average_temperature=",T1)
# elif number_of_days==2:
#     T1=float(input("please enter tempreture on the first day"))
#     T2=float(input("please entertemperature on the second day"))
#     print("average_temperature=",(T1+T2)/number_of_days)
# elif number_of_days==3:
#     T1=float(input("please enter tempreture on the first day"))
#     T2=float(input("please entertemperature on the second day"))
#     T3=float(input("please entertemperature on the third day"))
#     print("average_temperature=",(T1+T2+T3)/number_of_days)
# elif number_of_days==4:
#     T1=float(input("please enter tempreture on the first day"))
#     T2=float(input("please entertemperature on the second day"))
#     T3=float(input("please entertemperature on the third day"))
#     T4=float(input("please entertemperature on the third day"))
#     print("average_temperature=",(T1+T2+T3+T4)/number_of_days)

# average_temperature=(T1+T2+T3+T4+T5+T6+T7)/number_of_days
# print(average_temperature)

# n = int(input("Number of days: "))
# temps = [float(input(f"Temperature on day {d}: ")) for d in range(1, n + 1)]
# print("Average temperature =", sum(temps) / n)

#claude idea for effcientcy 
n=int(input("please enter number of students(1-5):  "))
while not 1<=n<=5:
    n=int(input("Invalid. Please enter a number between 1 and 5: "))
grade=[float(input(f"grade of student  {r}"))for r in range(1,n+1)]
while not 1<=grade<=100:
    print(float(input("grade must be between 0 and 100:  ")))
print("average grade equals= ",sum(grade) /n)

# print(5%5)#remainder
# print(5//6)#whole nuber
# print(5/2)#acual division


