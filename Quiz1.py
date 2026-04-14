# Quiz1.py - Basic Animal Quiz Game
def quiz():
    print("=" * 30)
    print("Welcome to the Animal Quiz!")
    print("=" * 30)
    print("Answer the following questions by entering a/b/c\n")

    # 题目与答案列表
    questions = [
        "1. What is the largest animal on Earth?:\na. Blue Whale\nb. Mouse\nc. Cat\n",
        "2. Which bird can fly backwards?:\na. Cuckoo\nb. Eagle\nc. Hummingbird\n",
        "3. What is the only mammal capable of flight?:\na. Bat\nb. Squirrel\nc. Dolphin\n"
    ]
    answers = ["a", "c", "a"]
    score = 0

    # 遍历题目并获取用户输入
    for i in range(len(questions)):
        user_answer = input(questions[i]).strip().lower()
        if user_answer == answers[i]:
            print("✅ Correct!\n")
            score += 1
        else:
            print("❌ Incorrect!\n")

    # 输出最终得分
    print("=" * 30)
    print("Quiz Completed!")
    print(f"Your Score: {score}/{len(questions)}")
    print("=" * 30)


if __name__ == "__main__":
    quiz()