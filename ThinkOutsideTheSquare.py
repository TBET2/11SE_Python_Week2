length = int(input("Enter the length of the side? "))
count = 1
mid = 0
# leng = int(len(length))
for i in range(length):
    #print(count)
    if count == 1 or count == length:
        print("* " * length)
        count += 1
    elif mid == 0 or mid != length:
        print("* " + (length - 2) * "  " + "*")
        mid +=1
        count += 1



## PROBLEM IS THAT THE BOTTOM LINE DOESN'T ISN'T FULL 
