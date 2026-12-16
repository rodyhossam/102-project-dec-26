# #1
# word=input("please enter the string to reverse:  ")
# new=""
# for i in range (-1,(-len(word))-1,-1):
#     new=new+word[i]
# print(new)

# #2
# email = input("Enter your email: ")
# at_index = email.index("@")
# dot_index = email.index(".", at_index)
# domain = email[at_index + 1 : dot_index]
# print("Domain:", domain)

# #3
# word=input("type the word:  ")
# count=0
# small=word.lower()
# for letter in small:

#     if letter=="e":
#         count+=1
# flip=""
# print("number of ‘e’ is : ", count)
# new_word="ma"
# for i in range(2,(len(word)),1):
#     flip= flip+word[i]
# print(new_word+flip)

# #4
# word=input("enter a word")
# fliped=""
# for i in range (-1,-len(word)-1,-1):
#     fliped+= word[i]
# if fliped.lower()==word.lower():
#     print("palindrome")
# else:
#     print("Not palindrome")

# #5
# w1=input("enter1 ")
# w2=input("enter2 ")
# if len(w1)>len(w2):
#     big=w1
#     small=w2
# else:
#     big=w2
#     small=w1
# l=[]
# for letter1 in small:
#     for letter2 in big:
#         if letter1 ==letter2:
#             l.append(letter1)
#             break
#         else:
#             continue

# print("count equal  ",len(l))
# for i in l:
#     print(i)

# #6
# names = ["John Doe", "Jane Smith", "Alice Johnson", "Bob Brown"]

# print("First names:")
# for full_name in names:
#     first_name = full_name.split()[0]
#     print(first_name)

# #7
# word = "information"

# print(word[2:6])
# print(word[5:])
# print(word[::2])



#lab 77777777777


# def calculator(n1,n2,operator):
#     if(operator=="/") and (n2==0):
#           return("Zero Division Error")
#     elif (operator=="/"):
#           return(n1/n2)
#     elif(operator=="+"):
#           return(n1+n2)
#     elif(operator=="-"):
#           return(n1-n2)
#     elif(operator=="*"):
#           return(n1*n2)
#     else:
#           return("Not defined operator")
    
# print(calculator(2,0,"/"))



#222
# def vowel(word):
      
#      count=0
#      for letter in word:
#             if letter=="i"or letter=="e"or letter=="a"or letter== "o" or letter=="u":
#                   count+=1
#      return (count)

# print (vowel("programming"))


#333333333
# def merge (a,b):
#       count=0
#       l=[]
#       for i in a:
#             for j in b:
#                 if i==j:
#                     count+=1
#                 else:
#                      continue
#                 if(count==0):
#                      l.append(j)

# def merge(a,b):
#     l=a+b
#     l2=set(l)
#     return(list(l2))

# print(merge([1,2,3,4,5],[2,3,5,6,7,8]))


#444444444


# def reverse(word):
#     x=word.split(" ")
#     new=""
#     for i in range (-1,(-len(word))-1,-1):
#         new=new+word[i]
#         for i in x:
#             scentence=new
#     return(scentence)
        
def reverse_words(sentence):
  words = sentence.split()
  reversed_words = [word[::-1] for word in words]
  return " ".join(reversed_words)    

print(reverse_words("hellooooo meeff ef"))
        

      

                  

                  

                  
                  





