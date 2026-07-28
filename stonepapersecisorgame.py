import random
choices =("stone","paper","scissor")
while True:
    computer = random.choice(choices)
    human = input("please choose stone,paper or scissor := ")
    if human not in choices:
                print("its invalid choice")
                continue
    if human == computer:
        print("match draw")
    elif(
           (human == "stone" and computer == "scissor") or \
           (human == "scissor" and computer == "paper") or \
           (human == "paper" and computer == "stone")
        ):
        print("you won")
    else:
           print ("you losse")
    print("you chose",human)
    print("computer chose",computer)
        
    
