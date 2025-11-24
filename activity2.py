try:
    num_1,num_2=eval(input("Enter two numbers seperated by a comma:"))
    result=num_1/num_2
    print(f"The result is {result}")
except ZeroDivisionError as ze:
    print(f"Division by zero is an error {ze}")
except SyntaxError as se:
    print(f"Comma missing between the numbers is an error {se}")
except:
    print("Wrong input")
else:
    print("No errors")
finally:
    print("This block is executed no matter what")