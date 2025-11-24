valid=False
while not valid:
    try:
        num_1=int(input("Enter a number:"))
        while num_1%2==0:
            print("Bye")
        valid=True
    except ValueError as ve:
        print(f"There is a value error {ve}")