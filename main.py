import tkinter as tk

# Application settings
window = tk.Tk()
window.title("Cybersecurity Quiz App")
window.geometry("750x600")
window.configure(bg="#101827")

# Quiz questions
questions = [
    {
        "question": "What is phishing?",
        "options": [
            "Computer hardware",
            "A scam that steals sensitive information",
            "A programming language",
            "A network cable"
        ],
        "answer": "A scam that steals sensitive information"
    },
    {
        "question": "Which is the strongest password practice?",
        "options": [
            "Using your birth date",
            "Using the same password everywhere",
            "Using long, unique passwords",
            "Using your name and age"
        ],
        "answer": "Using long, unique passwords"
    },
    {
        "question": "What does HTTPS primarily protect?",
        "options": [
            "Data stored on your computer",
            "Data transmitted between browser and server",
            "Your computer hardware",
            "Your internet speed"
        ],
        "answer": "Data transmitted between browser and server"
    },
    {
        "question": "What is malware?",
        "options": [
            "Malicious software",
            "A security certificate",
            "A network protocol",
            "A backup system"
        ],
        "answer": "Malicious software"
    },
    {
        "question": "What is Multi-Factor Authentication?",
        "options": [
            "Using multiple usernames",
            "Using two or more different verification factors",
            "Changing passwords every hour",
            "Using multiple browsers"
        ],
        "answer": "Using two or more different verification factors"
    },
    {
        "question": "Which method is recommended for securely storing user passwords?",
        "options": [
            "Plain text storage",
            "Base64 encoding",
            "Salted password hashing using Argon2id",
            "Storing passwords in a text file"
        ],
        "answer": "Salted password hashing using Argon2id"
    },
    {
        "question": "What is the best protection against SQL Injection?",
        "options": [
            "Using parameterized queries",
            "Disabling the firewall",
            "Using longer URLs",
            "Hiding database names"
        ],
        "answer": "Using parameterized queries"
    },
    {
        "question": "Which technique helps prevent Cross-Site Scripting (XSS)?",
        "options": [
            "Disabling HTTPS",
            "Context-aware output encoding",
            "Sharing administrator passwords",
            "Removing database backups"
        ],
        "answer": "Context-aware output encoding"
    },
    {
        "question": "What does the Principle of Least Privilege mean?",
        "options": [
            "Everyone gets administrator access",
            "Users receive only the permissions they need",
            "Passwords should never expire",
            "All files must be public"
        ],
        "answer": "Users receive only the permissions they need"
    },
    {
        "question": "What is the main difference between hashing and encryption?",
        "options": [
            "Both are always reversible",
            "Hashing is designed to be one-way, encryption is reversible with a key",
            "Encryption does not use keys",
            "Hashing is used only for images"
        ],
        "answer": "Hashing is designed to be one-way, encryption is reversible with a key"
    },
    {
        "question": "What is used in asymmetric cryptography?",
        "options": [
            "One shared key only",
            "A public and private key pair",
            "No keys at all",
            "Only a password"
        ],
        "answer": "A public and private key pair"
    },
    {
        "question": "What does the 3-2-1 backup rule recommend?",
        "options": [
            "3 passwords, 2 users, 1 computer",
            "3 copies, 2 types of media, 1 offsite copy",
            "3 computers, 2 networks, 1 firewall",
            "3 files, 2 folders, 1 password"
        ],
        "answer": "3 copies, 2 types of media, 1 offsite copy"
    },
    {
        "question": "A browser displays a certificate warning for a banking website. What should you do?",
        "options": [
            "Ignore the warning",
            "Enter your password quickly",
            "Stop and verify the website before proceeding",
            "Disable browser security"
        ],
        "answer": "Stop and verify the website before proceeding"
    },
    {
        "question": "What is an appropriate first response to a suspected ransomware infection on a computer?",
        "options": [
            "Continue using the computer",
            "Isolate it from the network and notify the security team",
            "Share the infected files",
            "Disable all security controls"
        ],
        "answer": "Isolate it from the network and notify the security team"
    },
    {
        "question": "What is the primary purpose of DNSSEC?",
        "options": [
            "Encrypting all internet traffic",
            "Authenticating DNS data and protecting its integrity",
            "Increasing internet speed",
            "Blocking every malware download"
        ],
        "answer": "Authenticating DNS data and protecting its integrity"
    }
]

# Variables
current_question = 0
score = 0
selected_answer = tk.StringVar()

# Clear existing screen
def clear_window():
    for widget in window.winfo_children():
        widget.destroy()


# Welcome screen
def show_welcome():
    clear_window()

    tk.Label(
        window,
        text="CYBERSECURITY QUIZ",
        font=("Arial", 26, "bold"),
        bg="#101827",
        fg="#00FF99"
    ).pack(pady=70)

    tk.Label(
        window,
        text="Test Your Cybersecurity Knowledge!",
        font=("Arial", 17),
        bg="#101827",
        fg="white"
    ).pack(pady=20)

    tk.Button(
        window,
        text="START QUIZ",
        font=("Arial", 16, "bold"),
        bg="#00FF99",
        fg="#101827",
        command=start_quiz,
        padx=25,
        pady=12
    ).pack(pady=40)


# Start quiz
def start_quiz():
    global current_question, score

    current_question = 0
    score = 0

    show_question()


# Display question
def show_question():
    global selected_answer, feedback_label
    global action_button, option_buttons

    clear_window()

    selected_answer = tk.StringVar()
    option_buttons = []

    tk.Label(
        window,
        text="CYBERSECURITY QUIZ",
        font=("Arial", 23, "bold"),
        bg="#101827",
        fg="#00FF99"
    ).pack(pady=20)

    tk.Label(
        window,
        text=f"Question {current_question + 1} of {len(questions)}",
        font=("Arial", 13),
        bg="#101827",
        fg="#00FF99"
    ).pack(pady=10)

    q = questions[current_question]

    tk.Label(
        window,
        text=q["question"],
        font=("Arial", 18, "bold"),
        bg="#101827",
        fg="white",
        wraplength=650
    ).pack(pady=25)

    for option in q["options"]:

        button = tk.Radiobutton(
            window,
            text=option,
            variable=selected_answer,
            value=option,
            font=("Arial", 12),
            bg="#101827",
            fg="white",
            selectcolor="#263449",
            activebackground="#101827",
            activeforeground="white",
            wraplength=600,
            justify="left"
        )

        button.pack(pady=8, anchor="w", padx=60)
        option_buttons.append(button)

    feedback_label = tk.Label(
        window,
        text="",
        font=("Arial", 13),
        bg="#101827",
        fg="#00FF99"
    )

    feedback_label.pack(pady=15)

    action_button = tk.Button(
        window,
        text="SUBMIT ANSWER",
        font=("Arial", 14, "bold"),
        bg="#00FF99",
        fg="#101827",
        command=check_answer
    )

    action_button.pack(pady=15)


# Check selected answer
def check_answer():
    global score

    if selected_answer.get() == "":
        feedback_label.config(
            text="Please select an answer!",
            fg="#FF5555"
        )
        return

    correct_answer = questions[current_question]["answer"]

    for button in option_buttons:
        button.config(state="disabled")

    if selected_answer.get() == correct_answer:
        score += 1

        feedback_label.config(
            text="Correct Answer! Great job!",
            fg="#00FF99"
        )

    else:
        feedback_label.config(
            text=f"Wrong! Correct answer: {correct_answer}",
            fg="#FF5555"
        )

    if current_question == len(questions) - 1:

        action_button.config(
            text="VIEW RESULT",
            command=show_result
        )

    else:

        action_button.config(
            text="NEXT QUESTION",
            command=next_question
        )


# Move to next question
def next_question():
    global current_question

    current_question += 1
    show_question()


# Final result
def show_result():
    clear_window()

    percentage = (score / len(questions)) * 100

    tk.Label(
        window,
        text="QUIZ COMPLETED!",
        font=("Arial", 27, "bold"),
        bg="#101827",
        fg="#00FF99"
    ).pack(pady=70)

    tk.Label(
        window,
        text=f"Your Score: {score} / {len(questions)}",
        font=("Arial", 23, "bold"),
        bg="#101827",
        fg="white"
    ).pack(pady=20)

    tk.Label(
        window,
        text=f"Percentage: {percentage:.0f}%",
        font=("Arial", 18),
        bg="#101827",
        fg="#00FF99"
    ).pack(pady=15)

    tk.Button(
        window,
        text="RESTART QUIZ",
        font=("Arial", 15, "bold"),
        bg="#00FF99",
        fg="#101827",
        command=start_quiz,
        padx=25,
        pady=12
    ).pack(pady=40)


# Open welcome screen
show_welcome()

# Run application
window.mainloop()