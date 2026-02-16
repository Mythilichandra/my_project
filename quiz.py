import random

def create_questions():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["London", "Berlin", "Paris", "Madrid"],
            "correct": 2
        },
        {
            "question": "What is 2 + 2?",
            "options": ["3", "4", "5", "6"],
            "correct": 1
        },
        {
            "question": "Which planet is closest to the Sun?",
            "options": ["Venus", "Mercury", "Earth", "Mars"],
            "correct": 1
        },
        {
            "question": "What is the largest ocean?",
            "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
            "correct": 3
        },
        {
            "question": "In what year did the Titanic sink?",
            "options": ["1912", "1905", "1920", "1898"],
            "correct": 0
        }
    ]
    
    for question in questions:
        if not (0 <= question["correct"] < len(question["options"])):
            raise ValueError(f"Invalid correct answer index for: {question['question']}")
    
    return questions

def display_question(question_num, question_data):
    print(f"\nQuestion {question_num}: {question_data['question']}")
    for idx, option in enumerate(question_data['options']):
        print(f"  {idx + 1}. {option}")

def get_user_answer():
    while True:
        try:
            answer = int(input("Your answer (1-4): "))
            if answer < 1 or answer > 4:
                print("Please enter a number between 1 and 4.")
                continue
            return answer - 1
        except ValueError:
            print("Invalid input. Please enter a number.")

def run_quiz():
    questions = create_questions()
    score = 0
    total = len(questions)
    
    print("=" * 50)
    print("Welcome to the Quiz Application!")
    print("=" * 50)
    
    for idx, question in enumerate(questions, 1):
        display_question(idx, question)
        user_answer = get_user_answer()
        
        if user_answer == question["correct"]:
            print("✓ Correct!")
            score += 1
        else:
            print(f"✗ Wrong! The correct answer is: {question['options'][question['correct']]}")
    
    percentage = (score / total) * 100
    
    print("\n" + "=" * 50)
    print(f"Quiz Completed!")
    print(f"Your Score: {score}/{total} ({percentage:.1f}%)")
    print("=" * 50)
    
    if percentage == 100:
        print("Outstanding! Perfect score!")
    elif percentage >= 80:
        print("Great job! You did very well!")
    elif percentage >= 60:
        print("Good effort! Keep practicing!")
    else:
        print("Better luck next time!")

if __name__ == "__main__":
    run_quiz()
