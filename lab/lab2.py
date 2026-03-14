color = input("\nEnter fruit color: ").lower()
size = input("Enter fruit size (small/medium/large): ").lower()

if color == "red" and size == "medium":
    print("Fruit is Apple")
elif color == "yellow" and size == "long":
    print("Fruit is Banana")
elif color == "orange" and size == "medium":
    print("Fruit is Orange")
else:
    print("Fruit not identified")