def greet (name):
    print("Hello,",name)
greet("ali")

def area (length,width):
    print(length*width)
area(4,5)

rating=[5,4,5,4]
print(len(rating))
print(rating[0])
print(sum(rating)/len(rating))

prices={"coffee":15,
        "tea":10,
        "water":5
        }
print(prices["tea"])
print(3*prices["coffee"])
print(3*prices["coffee"]+2*prices["water"])