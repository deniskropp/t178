#!/usr/bin/env python3
"""
Progress Tracker for AI Tutoring System

This module implements the logic for tracking user progress and performance.
"""

class ProgressTracker:
    def __init__(self):
        self.users = {}
        
    def add_user(self, user_id, user_data):
        """
        Add a new user to the progress tracker.
        
        Args:
            user_id (str): The ID of the user.
            user_data (dict): A dictionary containing user data.
        
        Returns:
            dict: The added user.
        """
        user = {
            "id": user_id,
            "name": user_data.get("name", "Unknown"),
            "quizzes": [],
            "performance": {"total_score": 0, "total_quizzes": 0}
        }
        self.users[user_id] = user
        return user
        
    def get_user(self, user_id):
        """
        Retrieve a user by their ID.
        
        Args:
            user_id (str): The ID of the user to retrieve.
        
        Returns:
            dict: The user with the specified ID.
        """
        return self.users.get(user_id)
        
    def add_quiz_result(self, user_id, quiz_result):
        """
        Add a quiz result to a user's progress.
        
        Args:
            user_id (str): The ID of the user.
            quiz_result (dict): A dictionary containing the quiz result.
        
        Returns:
            dict: The updated user.
        """
        user = self.get_user(user_id)
        if not user:
            return None
            
        quiz_result["id"] = len(user["quizzes"]) + 1
        user["quizzes"].append(quiz_result)
        
        # Update performance metrics
        user["performance"]["total_score"] += quiz_result.get("score", 0)
        user["performance"]["total_quizzes"] += 1
        
        return user
        
    def get_progress(self, user_id):
        """
        Get the progress of a user.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            dict: A dictionary containing the progress of the user.
        """
        user = self.get_user(user_id)
        if not user:
            return {"quizzes": [], "performance": {"total_score": 0, "total_quizzes": 0}}
            
        return {
            "quizzes": user["quizzes"],
            "performance": user["performance"]
        }
        
    def get_performance_metrics(self, user_id):
        """
        Get the performance metrics of a user.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            dict: A dictionary containing the performance metrics of the user.
        """
        user = self.get_user(user_id)
        if not user:
            return {"average_score": 0, "total_quizzes": 0}
            
        total_quizzes = user["performance"]["total_quizzes"]
        average_score = user["performance"]["total_score"] / total_quizzes if total_quizzes > 0 else 0
        
        return {
            "average_score": average_score,
            "total_quizzes": total_quizzes
        }
