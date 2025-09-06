# Program to print "HELLO WORLD" in style, showing all letter combinations vertically
import time

# Add symbols you want to support here
symbols = list("!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~")
letters = [chr(i) for i in range(ord('A'), ord('Z')+1)] + [' '] + symbols

target = "HELLO WORLD!!!".upper()
result = ""

for ch in target:
    for l in letters:
        temp = result + l
        print(temp)
        time.sleep(0.01)
        if l == ch:
            result = temp
            break