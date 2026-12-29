#Write a program to implement a two-player rock-paper-scissors game with input validation.
p1 = input("Stone paper or scissors for p1 : ")
p2 = input("Stone paper or scissors for p2 : ")

if p1=="stone" :
    if p2=="paper":
        print("p2 wins!!")
    elif p2=="scissor" :
        print("p1 wins!!")
    else :
        print("None wins!!")
elif p1=="paper" :
    if p2=="stone":
        print("p1 wins!!")
    elif p2=="scissor" :
        print("p2 wins!!")
    else :
        print("None wins!!")
elif p1=="scissor" :
    if p2=="stone":
        print("p2 wins!!")
    elif p2=="paper" :
        print("p1 wins!!")
    else :
        print("None wins!!")
else :
    print("None wins!!")


# Output :
# Stone paper or scissors for p1 : paper
# Stone paper or scissors for p2 : scissor
# p2 wins!!
# Stone paper or scissors for p1 : stone
# Stone paper or scissors for p2 : stone
# None wins!!