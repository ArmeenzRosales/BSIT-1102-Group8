import tkinter as tk
from tkinter import messagebox
import random

# 10 questions for each difficulty level
QUESTION_BANK = {
    "Easy": [
        ("What does CPU stand for?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Unit", "Control Processing Utility"], 0),
        ("Which device is used for typing?", ["Monitor", "Keyboard", "Speaker", "Printer"], 1),
        ("Which one is an input device?", ["Monitor", "Projector", "Mouse", "Speaker"], 2),
        ("What is the brain of the computer?", ["CPU", "Mouse", "Keyboard", "Printer"], 0),
        ("Which of these is an operating system?", ["Google", "Windows", "Python", "HTML"], 1),
        ("Which device displays images?", ["Monitor", "Microphone", "Keyboard", "Scanner"], 0),
        ("What does RAM help the computer do?", ["Store temporary data", "Print papers", "Play sound only", "Connect a mouse"], 0),
        ("Which one is a web browser?", ["Excel", "Chrome", "Windows", "Python"], 1),
        ("What is used to move the pointer?", ["Speaker", "Mouse", "Printer", "Flash drive"], 1),
        ("Which is a storage device?", ["USB flash drive", "Monitor", "Keyboard", "Microphone"], 0)
    ],
    "Medium": [
        ("Which type of memory loses its data when power is turned off?", ["ROM", "RAM", "Hard drive", "SSD"], 1),
        ("What does URL stand for?", ["Uniform Resource Locator", "Universal Record Link", "User Reference Location", "Unified Resource Line"], 0),
        ("Which Python symbol is used for comments?", ["//", "#", "/*", "&"], 1),
        ("Which data type stores True or False?", ["String", "Integer", "Boolean", "Float"], 2),
        ("What is the result of 10 % 3 in Python?", ["3", "1", "0", "10"], 1),
        ("Which loop repeats while a condition is true?", ["if", "while", "print", "input"], 1),
        ("What does HTML mainly describe?", ["Webpage structure", "Computer hardware", "Sound editing", "Data storage"], 0),
        ("Which function gets input from a user in Python?", ["print()", "input()", "len()", "type()"], 1),
        ("Which operator checks equality in Python?", ["=", "==", "!=", ">"], 1),
        ("What is a list in Python?", ["A collection of items", "A type of loop", "A comparison operator", "A comment"], 0)
    ],
    "Hard": [
        ("What is the output of 2 ** 3 in Python?", ["5", "6", "8", "9"], 2),
        ("Which Python structure stores key-value pairs?", ["List", "Tuple", "Dictionary", "Set"], 2),
        ("What does the break statement do in a loop?", ["Skips one iteration", "Ends the loop", "Restarts the program", "Pauses the program"], 1),
        ("What is the result of bool(0) in Python?", ["True", "False", "0", "None"], 1),
        ("Which method adds an item to the end of a list?", ["add()", "insert_end()", "append()", "push()"], 2),
        ("What does len([2, 4, 6]) return?", ["2", "3", "4", "6"], 1),
        ("Which statement handles an exception in Python?", ["try-except", "if-else", "for-in", "def-return"], 0),
        ("What is the result of 5 // 2 in Python?", ["2.5", "3", "2", "1"], 2),
        ("Which keyword is used to define a function?", ["function", "define", "def", "fun"], 2),
        ("What is the output of 'Hi' * 3 in Python?", ["Hi3", "Hi Hi Hi", "HiHiHi", "Error"], 2)
    ]
}


# Convert the stored correct-answer index into the answer text.
def prepare_questions(difficulty):
    questions = []
    for question, choices, answer_index in QUESTION_BANK[difficulty]:
        questions.append({
            "question": question,
            "choices": choices.copy(),
            "answer": choices[answer_index]
        })
    random.shuffle(questions)
    return questions


def get_rating(score):
    if score == 100:
        return "Brain Master"
    elif score >= 75:
        return "Sharp Thinker"
    elif score >= 50:
        return "Getting There"
    return "Keep Practicing"


class BrainQuestApp:
    BG = "#F5F0FF"
    CARD = "#FFFFFF"
    PURPLE = "#7651B5"
    DARK_PURPLE = "#50347F"
    TEXT = "#292333"
    MUTED = "#756D82"
    GREEN = "#218653"
    RED = "#C44250"

    def __init__(self, root):
        self.root = root
        self.root.title("BrainQuest")
        self.root.geometry("760x600")
        self.root.minsize(650, 540)
        self.root.configure(bg=self.BG)
        self.show_welcome()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command,
            font=("Arial", 12, "bold"), bg=self.PURPLE, fg="white",
            activebackground=self.DARK_PURPLE, activeforeground="white",
            relief="flat", padx=20, pady=10, cursor="hand2"
        )

    def header(self, subtitle):
        bar = tk.Frame(self.root, bg=self.BG)
        bar.pack(fill="x", padx=35, pady=(22, 8))
        tk.Label(bar, text="BRAINQUEST", font=("Arial", 17, "bold"),
                 bg=self.BG, fg=self.DARK_PURPLE).pack(side="left")
        tk.Label(bar, text=subtitle, font=("Arial", 10),
                 bg=self.BG, fg=self.MUTED).pack(side="right")

    # WELCOME PAGE
    def show_welcome(self):
        self.clear()
        self.header("QUIZ AND ASSESSMENT SYSTEM")
        card = tk.Frame(self.root, bg=self.CARD, padx=45, pady=35)
        card.pack(fill="both", expand=True, padx=55, pady=22)

        tk.Label(card, text="Welcome to", font=("Arial", 17),
                 bg=self.CARD, fg=self.TEXT).pack(pady=(15, 0))
        tk.Label(card, text="BRAINQUEST!", font=("Arial", 34, "bold"),
                 bg=self.CARD, fg=self.PURPLE).pack(pady=(0, 12))
        tk.Label(
            card,
            text="Challenge your knowledge and discover what you know.",
            font=("Arial", 11), bg=self.CARD, fg=self.MUTED,
            wraplength=500
        ).pack(pady=(0, 25))

        self.button(card, "START QUIZ", self.show_difficulty).pack(fill="x", pady=7)
        tk.Button(
            card, text="How to Play", command=self.instructions,
            font=("Arial", 10, "underline"), bg=self.CARD,
            fg=self.PURPLE, relief="flat", cursor="hand2"
        ).pack(pady=15)

        tk.Button(self.root, text="Exit", command=self.root.destroy,
                  bg=self.BG, fg=self.MUTED, relief="flat").pack(pady=(0, 15))

    def instructions(self):
        messagebox.showinfo(
            "How to Play",
            "1. Click Start Quiz.\n"
            "2. Choose Easy, Medium, or Hard.\n"
            "3. Answer the 10 multiple-choice questions.\n"
            "4. Click Submit Answer to check your answer.\n"
            "5. Click Next Question to continue.\n"
            "6. View your score and rating at the end."
        )

    # DIFFICULTY SELECTION
    def show_difficulty(self):
        self.clear()
        self.header("CHOOSE YOUR LEVEL")
        card = tk.Frame(self.root, bg=self.CARD, padx=45, pady=35)
        card.pack(fill="both", expand=True, padx=55, pady=25)

        tk.Label(card, text="Choose Your Difficulty",
                 font=("Arial", 23, "bold"), bg=self.CARD,
                 fg=self.DARK_PURPLE).pack(pady=(25, 12))
        tk.Label(card, text="Each quiz contains 10 questions.",
                 font=("Arial", 11), bg=self.CARD,
                 fg=self.MUTED).pack(pady=(0, 22))

        for level in ("Easy", "Medium", "Hard"):
            self.button(
                card, level, lambda selected=level: self.start_quiz(selected)
            ).pack(fill="x", pady=8)

        tk.Button(card, text="Back", command=self.show_welcome,
                  bg=self.CARD, fg=self.MUTED, relief="flat").pack(pady=12)

    # START QUIZ
    def start_quiz(self, difficulty):
        self.difficulty = difficulty
        self.questions = prepare_questions(difficulty)
        self.index = 0
        self.correct = 0
        self.incorrect = 0
        self.show_question()

    # QUIZ SCREEN
    def show_question(self):
        self.clear()
        self.answered = False
        self.selected = tk.StringVar(value="")
        self.header(self.difficulty.upper() + " LEVEL")

        item = self.questions[self.index]
        card = tk.Frame(self.root, bg=self.CARD, padx=35, pady=25)
        card.pack(fill="both", expand=True, padx=40, pady=18)

        tk.Label(card, text=f"QUESTION {self.index + 1} OF 10",
                 font=("Arial", 11, "bold"), bg=self.CARD,
                 fg=self.PURPLE).pack(anchor="w", pady=(5, 18))

        tk.Label(card, text=item["question"], font=("Arial", 16, "bold"),
                 bg=self.CARD, fg=self.TEXT, wraplength=610,
                 justify="left").pack(anchor="w", pady=(0, 18))

        self.options = []
        choices = item["choices"].copy()
        random.shuffle(choices)

        for choice in choices:
            option = tk.Radiobutton(
                card, text=choice, variable=self.selected, value=choice,
                font=("Arial", 11), bg=self.CARD, fg=self.TEXT,
                activebackground=self.CARD, selectcolor="#EDE5FA",
                anchor="w", wraplength=590, padx=12, pady=8
            )
            option.pack(fill="x", pady=3)
            self.options.append(option)

        self.feedback = tk.Label(card, text="", font=("Arial", 11, "bold"),
                                 bg=self.CARD, fg=self.TEXT)
        self.feedback.pack(anchor="w", pady=(14, 5))

        self.action = self.button(card, "SUBMIT ANSWER", self.check_answer)
        self.action.pack(anchor="e", pady=(12, 0))

    # CHECK ANSWER AND SHOW FEEDBACK
    def check_answer(self):
        if self.answered:
            return
        if not self.selected.get():
            messagebox.showwarning("No Answer", "Please select an answer.")
            return

        correct_answer = self.questions[self.index]["answer"]
        self.answered = True

        if self.selected.get() == correct_answer:
            self.correct += 1
            self.feedback.config(text="Correct! Well done!", fg=self.GREEN)
        else:
            self.incorrect += 1
            self.feedback.config(
                text=f"Incorrect. Correct answer: {correct_answer}",
                fg=self.RED
            )

        for option in self.options:
            option.config(state="disabled")

        self.action.config(text="NEXT QUESTION", command=self.next_question)

    # NEXT QUESTION
    def next_question(self):
        self.index += 1
        if self.index < len(self.questions):
            self.show_question()
        else:
            self.show_result()

    # RESULT SCREEN
    def show_result(self):
        self.clear()
        self.header("QUIZ COMPLETED")
        score = (self.correct / len(self.questions)) * 100
        rating = get_rating(score)

        card = tk.Frame(self.root, bg=self.CARD, padx=35, pady=25)
        card.pack(fill="both", expand=True, padx=55, pady=20)

        tk.Label(card, text="Quiz Completed!", font=("Arial", 25, "bold"),
                 bg=self.CARD, fg=self.DARK_PURPLE).pack(pady=(8, 4))
        tk.Label(card, text=f"{score:.0f}%", font=("Arial", 38, "bold"),
                 bg=self.CARD, fg=self.PURPLE).pack(pady=4)
        tk.Label(card, text=rating, font=("Arial", 18, "bold"),
                 bg=self.CARD, fg=self.GREEN if score >= 75 else self.PURPLE
                 ).pack(pady=(0, 18))

        tk.Label(card, text=f"Correct Answers: {self.correct} / 10",
                 font=("Arial", 13), bg=self.CARD, fg=self.TEXT).pack(pady=5)
        tk.Label(card, text=f"Incorrect Answers: {self.incorrect} / 10",
                 font=("Arial", 13), bg=self.CARD, fg=self.TEXT).pack(pady=5)

        self.button(card, "PLAY AGAIN", self.show_difficulty).pack(fill="x", pady=(22, 7))
        tk.Button(card, text="HOME", command=self.show_welcome,
                  bg=self.CARD, fg=self.MUTED, relief="flat").pack(pady=5)


# RUN THE APPLICATION
if __name__ == "__main__":
    root = tk.Tk()
    app = BrainQuestApp(root)
    root.mainloop()
