#Name: Max Clark
#Class: 5th Hour
#Assignment: HW14
import random
import time

Time = int(input("How long would you like to wait in milliseconds? (It will divid you number by 10) :"))
Time = Time / 10
Times = int(input("How many times do you want to run #2? :"))

#1. Create a while loop with variable i that counts down from 5 to 0 and then prints
#"Hello World!" at the end.

i = 6
while i != 0:
    i -= 1
    print(i)
    time.sleep(Time)
else:
    print("Hello World")

#2. Create a while loop that prints only even numbers between 1 and 30 (HINT: modulo).

times = 0
while times <= Times:
    RandomNumber = random.randint(1, 30)
    if RandomNumber % 2 == 0:
        print(RandomNumber)
        time.sleep(Time)
        times += 1
    else:
        times += 1

#3. Create a while loop that prints from 1 to 30 and continues (skips the number) if the
#number is divisible by 3.

Number = 0
while Number <= 30:
    if Number % 3 != 0:
        print(Number)
        Number += 1
        time.sleep(Time)
    else:
        Number += 1

#4. Create a while loop that randomly generates a number between 1 and 6, prints the result,
#and then breaks the loop if it's a 1.

RandomNumber = 0
while RandomNumber != 1:
    RandomNumber = random.randint(1, 6)
    print(RandomNumber)
    time.sleep(Time)


#5. Create a while loop that asks for a number input until the user inputs the number 0.

Number = int(input("Type a number:"))
while Number != 0:
    print("Wrong Number")
    Number = int(input("Type a whole number:"))
    time.sleep(Time)
else:
    print("You're done!")

