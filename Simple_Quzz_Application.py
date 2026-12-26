questions = {
    "What is the capital of India?": "delhi",
    "Which language is used for Python programming?": "python",
    "What is 10 * 5?": "50",
    "Which language is use for java programming?": "java",
    "Name of the scientist who developed Linux?": "linus torvalds",
    "what is the capital of Maharashtra?": "Mumbai",
    "when the linux was developed?": "1991",
    "what is the full form of RAM?": "Random Access Memory",
    "full form of CPU?": "Central Processing Unit",
    "what is the full form of ROM?": "Read Only Memory"
}

score = 0

for question, answer in questions.items():

    user_answer = input(question + " ")

    if user_answer.lower() == answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")

print("\nFinal Score:", score, "/", len(questions))