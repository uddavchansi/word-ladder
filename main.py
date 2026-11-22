
def check(word , target):
    while True:

        new_word = list(input("Enter your word:").strip().lower())
        
        if not(len(new_word) == 4):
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
            
        if word == target:
            print("YOU WIN!")
            break
        

def main():
    print(" CHANGE COLD --> WARM ")
    word = [ "c" , "o" , "l" , "d"]
    target = [ "w" , "a" , "r" , "m"]
    check(word , target)
        
main()