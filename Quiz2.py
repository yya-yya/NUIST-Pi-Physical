"""
Function: Interactive quiz with LED feedback (software simulation)
Hardware Logic: Correct answer → Green LED (GPIO17) ON; Incorrect → Red LED (GPIO18) ON
"""

import time


# 模拟LED控制函数（真实硬件版本见实验结论）
def led_green_on():
    """模拟绿灯点亮1秒后熄灭"""
    print("\n🟢 GREEN LED ON (Correct Answer!)")
    time.sleep(1)
    print("🟢 GREEN LED OFF\n")


def led_red_on():
    """模拟红灯点亮1秒后熄灭"""
    print("\n🔴 RED LED ON (Incorrect Answer!)")
    time.sleep(1)
    print("🔴 RED LED OFF\n")


def quiz():
    print("=" * 40)
    print("Python Basics Quiz with LED Feedback")
    print("=" * 40)
    print("Enter the letter of your answer (a/b/c/d/e)\n")

    questions = [
        "1. Which of the following is NOT a Python data type?\na) int\nb) float\nc) rational\nd) string\ne) bool\n",
        "2. Which of the following is NOT a built-in operation in Python?\na) +\nb) %\nc) abs()\nd) sqrt()\n",
        "3. In mixed-type expressions, Python converts:\na) floats to ints\nb) ints to strings\nc) both to strings\nd) ints to floats\n",
        "4. Best structure for multi-way decision:\na) if\nb) if-else\nc) if-elif-else\nd) try\n",
        "5. Statement to terminate a loop:\na) if\nb) exit\nc) continue\nd) break\n"
    ]
    answers = ["c", "d", "d", "c", "d"]
    score = 0

    for i in range(len(questions)):
        user_answer = input(questions[i]).strip().lower()
        if user_answer == answers[i]:
            led_green_on()
            score += 1
        else:
            led_red_on()

    # 输出最终结果
    print("=" * 40)
    print("Final Result")
    print("=" * 40)
    print(f"Total Questions: {len(questions)}")
    print(f"Correct Answers: {score}")
    print(f"Score: {score}/{len(questions)}")
    print("=" * 40)


if __name__ == "__main__":
    quiz()