from quizz import Question
from quizz_brain import QuizzBrain
from random import shuffle
import requests

def main():
    response = requests.get(url="https://opentdb.com/api.php?amount=10&category=18&type=multiple")
    response.raise_for_status()
    data = response.json()
    quizzes = []
    for quizz in data["results"]:
        question = quizz["question"]
        choices = quizz["incorrect_answers"] + [quizz["correct_answer"]]
        shuffle(choices)
        correct_answer = quizz["correct_answer"]
        ques = Question(question, choices, correct_answer)
        quizzes.append(ques)
    
    quizz = QuizzBrain(quizzes)
    while quizz.question_is_remaining():
        quizz.show_question()
    quizz.total_score()
    
if __name__ == "__main__":
    main() 