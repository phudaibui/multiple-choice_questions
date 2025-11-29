import html
class QuizzBrain:
    def __init__(self, quizzes):
        self.quizz_lists = quizzes
        self.score = 0 
        self.question_num = 0
        self.current_question = None 

    def answer_quizz(self, choices):
        user_answer = input("Enter your choice?: ")
        user_answer = user_answer.lower()
        while user_answer not in ["a", "b", "c", "d"]:
            print("Invalid answer! Please try again")
            user_answer = input("Enter your choice?: ")
        if user_answer == "a":
            choice = 0
        elif user_answer == "b":
            choice = 1
        elif user_answer == "c":
            choice = 2
        elif user_answer == "d":
            choice = 3
        user_answer = choices[choice]
        self.check_ans(user_answer)
    
    def show_question(self):
        self.current_question = self.quizz_lists[self.question_num].question
        multiple_choices = self.quizz_lists[self.question_num].choices 
        letters = ['A.', 'B.', 'C.', 'D.']
        # self.current_question = self.quizz_lists[self.question_num].question
        print(f"{self.question_num + 1}.{html.unescape(self.current_question)}")
        for i in  range(len(letters)):
            print(letters[i] + html.escape(multiple_choices[i]))
        self.answer_quizz(multiple_choices)

    def question_is_remaining(self):
        return self.question_num < len(self.quizz_lists)
    
    def check_ans(self, user_choice):
        answer = self.quizz_lists[self.question_num].answer
        if user_choice == answer:
            print("You gave the right answer!\n")
            self.score += 1
        else:
            print("You are stupid\n")
        self.question_num += 1
    
    def total_score(self):
        print("-----------------")
        print("Your total score is", self.score)

        
        