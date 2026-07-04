import random
def game_win(user,computer):
    if(user==computer):
        return None
    if(user=="snake" and computer=="water"):
        return True
    if(user=="water" and computer=="snake"):
        return False
    if(user=="water" and computer=="gun"):
        return True
    if(user=="gun" and computer=="water"):
        return False
    if(user=="gun" and computer=="snake"):
        return True
    if(user=="snake" and computer=="gun"):
        return False
random_no=random.randint(0,3)

if random_no==1:
    computer="snake"
elif random_no==2:
    computer="water"
else:
    computer="gun"
user=input("Choose any one among snake water gun :").lower()
result=game_win(user,computer)
print(f"you chose {user}")
print(f"computer_chose {computer}")
if result is None:
    print("result is draw")
elif (result):
    print("you win")
else:
    print("you lose")