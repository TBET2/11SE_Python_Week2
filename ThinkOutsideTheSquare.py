length = int(input("Enter the length of the side? "))
count = 0
mid = 0
# leng = int(len(length))
for i in range(length-1):
    if count == 0 or count == length:
        print("* " * length)
        count += 1
    if count != length and count != count:
        print("* " + (length - 2) * "  " + "*")



