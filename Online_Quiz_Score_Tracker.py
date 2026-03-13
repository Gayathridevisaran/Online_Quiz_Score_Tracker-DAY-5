quiz = {
    "1. What is the capital of India? ": "delhi",
    "2. Which language is used for web apps? ": "javascript",
    "3. What is 5 + 3? ": "8",
    "4. Who developed Python? ": "guido van rossum",
    "5. What does CPU stand for? ": "central processing unit"
}
score = 0
total_questions = len(quiz)
print("Welcome to the Online Quiz")
print("---------------------------")
for question, answer in quiz.items():
    user_answer = input(question).lower()
    if user_answer == answer:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is:", answer, "\n")
print("---------------------------")
print("Quiz Completed!")
print("Your Score:", score, "/", total_questions)
percentage = (score / total_questions) * 100
print("Percentage:", percentage, "%")
if percentage >= 80:
    print("Excellent Performance!")
elif percentage >= 50:
    print("Good Job!")
else:
    print("Keep Practicing!")