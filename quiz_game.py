import time
questions=[
        "what is 5+25?",
        "what is double 100?",
        "what is 10*3?",
        "what is 90/3?",
        "what is 24/6?"
    ]
answers=["30","200","30","30","4"]
score = 0
for i in range(len(questions)):
    print(questions[i])
    for timer in range(10,0,-1):
        time.sleep(1)
        print(timer)
    print("Time is up")

    
    user_answer=input("what is your answer? ")
    if user_answer.strip()==answers[i]:
        score=score+1

percentage=(score/5)*100
print(percentage)