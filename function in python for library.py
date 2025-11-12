'''print("welcome user! how can i help you")
def user(continue,exit):'''
print("welcome")
def run():
    print("press 1 for continue")
    print("press 2 for exit")
    a=int(input("press number to continue and exit : "))
    if a==1:
        book()
    elif a==2:
        print("thanks for visit")

        
def book():
    print("press 1 for book1 : psychology of money")
    print("press 2 for book2 : man is mortal")
    print("press 3 for book3")
    print("press 4 for book4")

    b=int(input("enter book number to continue"))
    if b==1:
       print("The Psychology of Money by Morgan Housel argues that financial success is more about behavior and psychology than intelligence, with key lessons including the importance of controlling emotions, understanding the power of compounding, and recognizing the roles of luck and risk. The book emphasizes that consistent saving, managing lifestyle creep, and building wealth slowly and steadily are more important than chasing quick gains, and that true wealth is the freedom to choose your own time and lifestyle.") 
    elif b==2:
        print("All Men Are Mortal is a novel by Simone de Beauvoir about an immortal man named Fosca who has seen history unfold over centuries, leading to his emotional detachment and a profound sense of alienation from humanity. When he meets the ambitious actress Regina, she is fascinated by his life, but he tries to convince her that his immortality is a curse, not a gift. The story explores themes of mortality, the meaning of life, love, and the paradox of eternal existence.")
        run()
book()        
    
