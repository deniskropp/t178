#!/usr/bin/env python3
"""
Main Application for AI Tutoring System

This module initializes and runs the AI Tutoring System.
"""

import sys
import os


from PySide6.QtWidgets import QApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QObject, Slot, Signal, Property

from src.backend.quiz_engine import QuizEngine
from src.backend.progress_tracker import ProgressTracker
from src.ai.adaptive_engine import AdaptiveEngine

class Backend(QObject):
    def __init__(self):
        super().__init__()
        self.quiz_engine = QuizEngine()
        self.progress_tracker = ProgressTracker()
        self.adaptive_engine = AdaptiveEngine()
        
    @Slot(str, result=str)
    def createUser(self, user_id):
        """
        Create a new user in the progress tracker.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            str: The ID of the created user.
        """
        user_data = {"name": "User " + user_id}
        user = self.progress_tracker.add_user(user_id, user_data)
        return user["id"]
        
    @Slot(str, result=str)
    def createQuiz(self, quiz_data):
        """
        Create a new quiz.
        
        Args:
            quiz_data (str): A JSON string containing quiz data.
        
        Returns:
            str: The ID of the created quiz.
        """
        import json
        quiz = self.quiz_engine.create_quiz(json.loads(quiz_data))
        return str(quiz["id"])
        
    @Slot(str, result=str)
    def startQuiz(self, quiz_id):
        """
        Start a quiz.
        
        Args:
            quiz_id (str): The ID of the quiz to start.
        
        Returns:
            str: The ID of the started quiz.
        """
        quiz = self.quiz_engine.start_quiz(int(quiz_id))
        return str(quiz["id"]) if quiz else ""
        
    @Slot(str, str, result=bool)
    def submitAnswer(self, question_id, answer):
        """
        Submit an answer to a quiz question.
        
        Args:
            question_id (str): The ID of the question.
            answer (str): The answer provided by the user.
        
        Returns:
            bool: True if the answer is correct, False otherwise.
        """
        return self.quiz_engine.submit_answer(int(question_id), answer)
        
    @Slot(result=str)
    def getProgress(self):
        """
        Get the progress of the current quiz.
        
        Returns:
            str: A JSON string containing the progress of the current quiz.
        """
        import json
        progress = self.quiz_engine.get_progress()
        return json.dumps(progress)
        
    @Slot(str, str, result=str)
    def addQuizResult(self, user_id, quiz_result):
        """
        Add a quiz result to a user's progress.
        
        Args:
            user_id (str): The ID of the user.
            quiz_result (str): A JSON string containing the quiz result.
        
        Returns:
            str: The ID of the updated user.
        """
        import json
        user = self.progress_tracker.add_quiz_result(user_id, json.loads(quiz_result))
        return user["id"] if user else ""
        
    @Slot(str, result=str)
    def getUserProgress(self, user_id):
        """
        Get the progress of a user.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            str: A JSON string containing the progress of the user.
        """
        import json
        progress = self.progress_tracker.get_progress(user_id)
        return json.dumps(progress)
        
    @Slot(str, result=str)
    def getPerformanceMetrics(self, user_id):
        """
        Get the performance metrics of a user.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            str: A JSON string containing the performance metrics of the user.
        """
        import json
        metrics = self.progress_tracker.get_performance_metrics(user_id)
        return json.dumps(metrics)
        
    @Slot(str, str, result=str)
    def createUserProfile(self, user_id, initial_data):
        """
        Create a user profile for adaptive learning.
        
        Args:
            user_id (str): The ID of the user.
            initial_data (str): A JSON string containing initial user data.
        
        Returns:
            str: The ID of the created user profile.
        """
        import json
        profile = self.adaptive_engine.create_user_profile(user_id, json.loads(initial_data))
        return profile["user_id"]
        
    @Slot(str, str, result=str)
    def updatePerformance(self, user_id, performance_data):
        """
        Update the performance history of a user.
        
        Args:
            user_id (str): The ID of the user.
            performance_data (str): A JSON string containing performance data.
        
        Returns:
            str: The ID of the updated user profile.
        """
        import json
        profile = self.adaptive_engine.update_performance(user_id, json.loads(performance_data))
        return profile["user_id"] if profile else ""
        
    @Slot(str, result=str)
    def getRecommendations(self, user_id):
        """
        Get recommendations for a user based on their performance.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            str: A JSON string containing recommendations for the user.
        """
        import json
        recommendations = self.adaptive_engine.get_recommendations(user_id)
        return json.dumps(recommendations)

if __name__ == "__main__":
    os.environ["QT_QUICK_BACKEND"] = "software"
    app = QApplication(sys.argv)
    engine = QQmlApplicationEngine()
    
    # Register the backend class
    backend = Backend()
    engine.rootContext().setContextProperty("backend", backend)
    
    # Load the main QML file
    engine.load("src/frontend/main.qml")
    
    if not engine.rootObjects():
        sys.exit(-1)
    
    sys.exit(app.exec())