#Name: Max Clark
#Class: 5th Hour
#Assignment: SC4

#You have been transferred to a new team working on a mobile game that allows you to dress up a
#model and rate other models in a "Project Runway" style competition.

#They want to start prototyping the rating system and are asking you to make it.
#This prototype needs to allow the user to input the number of players, let each player rate
#a single model from 1 to 5, and then give the average score of all of the ratings.

import time

RatingList = []
NumOfPlayers = int(input("Hello! Please input the number of players rating the model. :"))
Player = 1

time.sleep(0.7)

for a in range(NumOfPlayers):
    going = True
    while going == True:
        Choices = int(input(f"Player {Player}, please rate the model from one to five stars :"))
        if Choices > 5:
            print("This is not between one and five. try again")
        elif Choices < 1:
            print("This is not between one and five. try again")
        else:
            going = False
            Player += 1
            RatingList.append(Choices)
            time.sleep(0.3)

NewNum = 1
c = 0

for b in RatingList:
    NewNum += RatingList[c]
    c += 1
NewNum /= NumOfPlayers
print(f"The model got {NewNum} stars out of five.")





