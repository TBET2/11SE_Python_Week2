line = input("Enter the plaintext: ")
line = line.replace("o", "E")
line = line.replace("e", "O")
line = line.replace("ray", "YAR")
line = line.replace("yar", "RAY")
split = len(line)/2
line = line[split:] + line[:split]
print(line.upper())
