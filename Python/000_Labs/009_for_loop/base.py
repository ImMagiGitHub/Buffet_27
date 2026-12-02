le = int(input("Enter a length "))
ch = (input("Do you want the line to be vertical or horizontal? "))
if ch == "vertical":
    for a in range(0,le):
        print("*")
elif ch == "horizontal":
    for b in range(0,le):
        print("*", end=" ")