# Python program to demonstrate
# main() function
print("Hello")

# Defining main function
def main():
    print("hey there")
    var1 = "1234abb"
    x = var1.split()
    print(x)
    mylist = list(var1)
    print(mylist[1])
    print('----')
    next = 1
    for a in mylist:
        if next < len(mylist):
            if a == mylist[next]:
              
                break
            next = next + 1
        else:
              print("found match:", a)
                print("Index:", mylist.index(a), " AND Index:", next)

            break


# Using the special variable 
# __name__
if __name__=="__main__":
    main()