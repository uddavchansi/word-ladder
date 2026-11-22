import random



def validity(words):
    word = set()
    with open(words) as file:
        for line in file :
            word.add(line.strip().lower())
    return word

def check(word , target , valid_words):
    count = 0
    while True:
        new_word = list(input("Enter your word:").strip().lower())
        if new_word == ["q"]:
            break
        if "".join(new_word) not in valid_words:
            print("THE WORD SHOULD BE VALID.")
            continue
        if not(len(new_word) == len(word)):
            print("THE LENGTH OF THE WORD MUST BE SAME AS THE ORIGINAL WORD.")
            continue
        change = 0 
        for i in range(len(word)):
            if not(new_word[i] == word[i])  : 
                change += 1
        if change > 1:
            print("YOU CAN ONLY CHANGE ONE LETTER AT A TIME.")
            continue
        elif change == 0:
            print("THE WORD CANNOT BE SAME AS BEFORE.")
            continue
        else :
            word = new_word
            print("".join(word))
            count += 1
        
        if word == target:
            print("YOU WIN!")
            print (f"NUMBER OF TRIES : {count}")
            
            
            break


def main():
    valid_words = validity("words.txt")
    while True:
        try:
            diff = int(input ( """SELECT DIFFICULTY (1/2/3):
1.EASY
2.MEDIUM
3.HARD
(ENTER Q TO QUIT MID GAME.)
""" ))
        except ValueError:
            print("PLEASE ENTER (1/2/3):")
            continue
        if diff == 1:
            puzzle = [("cat", "dog"),("dog", "pig"), ("pen", "pig"),  ("hat", "pen"),  ("red", "bad"), ]
            start , goal = random.choice(puzzle)
            break
        elif diff == 2:
            puzzle = [("cold", "warm"),("love", "hate"),("word", "warm"),("ship", "step"),("moon", "boat"),("ball", "bolt"),("park", "bank"),("mine", "wire"),("sale", "bake"),]
            start , goal = random.choice(puzzle)
            break
        elif diff == 3:
            puzzle = [("stone", "shore"),("plant", "place"),("crane", "grape"),]
            start , goal = random.choice(puzzle)
            break
        else :
            print("INVALID INPUT!")
            continue
    

    print(f" CHANGE {start.upper()} --> {goal.upper()} ")
    word = list(start)
    target = list(goal)
    check(word , target , valid_words)
    
if __name__ == "__main__":
    main()