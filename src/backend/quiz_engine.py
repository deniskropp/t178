#!/usr/bin/env python3
"""
Quiz Engine for AI Tutoring System

This module implements the core logic for generating and managing quizzes.
"""

class QuizEngine:
    def __init__(self):
        self.quizzes = []
        self.current_quiz = None
        
    def create_quiz(self, quiz_data):
        """
        Create a new quiz.
        
        Args:
            quiz_data (dict): A dictionary containing quiz data.
        
        Returns:
            dict: The created quiz.
        """
        quiz = {
            "id": len(self.quizzes) + 1,
            "title": quiz_data.get("title", "Untitled Quiz"),
            "questions": quiz_data.get("questions", []),
            "difficulty": quiz_data.get("difficulty", "medium")
        }
        self.quizzes.append(quiz)
        return quiz
        
    def get_quiz(self, quiz_id):
        """
        Retrieve a quiz by its ID.
        
        Args:
            quiz_id (int): The ID of the quiz to retrieve.
        
        Returns:
            dict: The quiz with the specified ID.
        """
        for quiz in self.quizzes:
            if quiz["id"] == quiz_id:
                return quiz
        return None
        
    def start_quiz(self, quiz_id):
        """
        Start a quiz.
        
        Args:
            quiz_id (int): The ID of the quiz to start.
        
        Returns:
            dict: The started quiz.
        """
        quiz = self.get_quiz(quiz_id)
        if quiz:
            self.current_quiz = quiz
        return quiz
        
    def submit_answer(self, question_id, answer):
        """
        Submit an answer to a quiz question.
        
        Args:
            question_id (int): The ID of the question.
            answer (str): The answer provided by the user.
        
        Returns:
            bool: True if the answer is correct, False otherwise.
        """
        if not self.current_quiz:
            return False
            
        for question in self.current_quiz["questions"]:
            if question["id"] == question_id:
                return question["correct_answer"] == answer
        return False
        
    def get_progress(self):
        """
        Get the progress of the current quiz.
        
        Returns:
            dict: A dictionary containing the progress of the current quiz.
        """
        if not self.current_quiz:
            return {"completed": 0, "total": 0, "score": 0}
            
        completed = sum(1 for question in self.current_quiz["questions"] if question.get("answered", False))
        total = len(self.current_quiz["questions"])
        score = sum(1 for question in self.current_quiz["questions"] if question.get("correct", False))
        
        return {"completed": completed, "total": total, "score": score}
