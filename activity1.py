try:
    num_1=int(input("Enter a number"))
    print(f"The entered number is {num_1}")
except ValueError as ve:
    print(f"There has been a value error {ve}")
