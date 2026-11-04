#Name: Max Clark
#Class: 5th Hour
#Assignment: SC3

import time

#A common exercise in computer science is "FizzBuzz". The rules of
#the game are simple. Count from 1 to 100 but with every number that
#is divisible by 3 you say "Fizz" instead of the number,
#every number divisible by 5 you say "Buzz" instead,
#and if it's divisible by both you say "FizzBuzz".

#Create a while loop that follows the rules of the game.

Time = int(input("What is your time per calculation in seconds times 10? :"))
Time = Time / 10
Number = 0

while Number < 100:
    Number += 1
    time.sleep(Time)
    if Number % 3 == 0:
        if Number % 5 == 0:
            print("FizzBuzz")
        else: print("Fizz")
    else:
        if Number % 5 == 0:
            print("Buzz")
        else:
            print(Number)


