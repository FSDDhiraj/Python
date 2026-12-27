#what are functions, reusable block of code that executes on calling the function name
# def greet():
#     print("hello")
# greet()
#parameters and arguments
#parameters are variable written in function defintion
#Arguments are the values passed to function when calling
# def greet(name,a,b):
#     print("Addition of numbers {name}",a+b)
# greet(dhiraj,2,4)

#Check string is palandrom or not
# def pallindrom(str):
#     rev =""
#     for i in range(len(str)-1,-1,-1):
#         rev = rev + str[i]
#     if rev == str:
#         print("Pallindrome")
#     else:
#         print("not pallindrome")
# pallindrom("dhiraj")

#------------------------------------------------------------------
function calculateTotal(price, taxRate) {
  const tax = price * taxRate;
  return price + tax;
}

const total = calculateTotal(100, 0.18);
console.log(total); // 118
