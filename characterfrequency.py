a = input("Enter a string:")
char = input("Enter the character:")
count = 0
for i in a:
    if char == i:
        count+=1 
print("frequency of your character:", count)