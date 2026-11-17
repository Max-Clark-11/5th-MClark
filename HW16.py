#Name: Max Clark
#Class: 5th Hour
#Assignment: HW16


#1. import the "random" library

import random
import time

#2. print "Hello World!"

print("Hello World")

#3. Create three variables named a, b, and c, and allow the user to input an integer for each.

print("We need three integers")
a = int(input("Enter an integer: "))
b = int(input("Enter another integer: "))
c = int(input("Enter another new integer: "))

#4. Add a and b together, then divide the sum by c. Print the result.

d = (a + b) / c
print(f"The sum of a and b, divided by c, is {d}")

#5. Round the result from #3 up or down, and then determine if it is even or odd.

e = (round(d))
if e % 2 == 0:
    print(f"The number {e} is even")
else:
    print(f"The number {e} is odd")

#6. Create a list of five different random integers between 1 and 10.

RandomList = [random.randint(1, 10), random.randint(1, 10), random.randint(1, 10), random.randint(1, 10), random.randint(1, 10)]

#7. Print the 4th number in the list.

print(RandomList[3])

#8. Append another integer to the end of the list, also random from 1 to 10.

RandomList.append(random.randint(1, 10))

#9. Sort the list from lowest to highest and then print the 4th number in the list again.

RandomList.sort(reverse = False)
print(RandomList)
print(RandomList[3])

#10. Create a while loop that starts at 1, prints i and then adds i to itself until it is greater than 100.

i = 1
while i <= 100:
    print(i)
    i += 1

#11. Create a list containing the names of five other students in the classroom.

Class = ["Cruz" , "Santi" , "Wyatt" , "Ethan" , "Echo"]

#12. Create a for loop that individually prints out the names of each student in the list.

for f in Class:
    print(f)

#13. Create a for loop that counts from 1 to 100, but ends early if the number is a multiple of 10.

j = 1
while j <= 100:
    print(j)
    j += 1
    if j % 10 == 0:
        break

#14. Free space. Do something creative. :)

print("You are going to have to count how many times you see $.")
time.sleep(1)
Choices = int(input("How many ties do you want to run the program? :"))

Money = 0

for k in range(1, Choices+1):
    time.sleep(0.06)
    randNum = random.randint(1, 10)
    if randNum >= 9:
        print("$")
        Money += 1
    else:
        print()

Choices = int(input("How many times did you see $? :"))

time.sleep(2.5)

if Choices == Money:
    print("You are correct!")
else:
    if Choices - Money <= 5:
        print("You were close")
    elif Money - Choices <= 5:
        print("You were close")
    else:
        print("You are wrong!")





