#Exception handling
# errors and exception, are those who disrupt the flow of code base.
#We have to handle them with using different keywords and making solution using them so our other code can execute smoothly
a = int(input("tell your number : "))
try:
    print(10/a)
except ZeroDivisionError:
    print("Sorry you can't divide by 0")
except Exception as err:
    print("sry there is an error in err")
print("ok i hve done the division")
