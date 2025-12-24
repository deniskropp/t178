#!/usr/bin/env python3
"""
Adaptive Engine for AI Tutoring System

This module implements the logic for adaptive learning algorithms.
"""

class AdaptiveEngine:
    def __init__(self):
        self.user_profiles = {}
        
    def create_user_profile(self, user_id, initial_data):
        """
        Create a user profile for adaptive learning.
        
        Args:
            user_id (str): The ID of the user.
            initial_data (dict): A dictionary containing initial user data.
        
        Returns:
            dict: The created user profile.
        """
        profile = {
            "user_id": user_id,
            "learning_style": initial_data.get("learning_style", "visual"),
            "difficulty_level": initial_data.get("difficulty_level", "medium"),
            "performance_history": []
        }
        self.user_profiles[user_id] = profile
        return profile
        
    def get_user_profile(self, user_id):
        """
        Retrieve a user profile by their ID.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            dict: The user profile with the specified ID.
        """
        return self.user_profiles.get(user_id)
        
    def update_performance(self, user_id, performance_data):
        """
        Update the performance history of a user.
        
        Args:
            user_id (str): The ID of the user.
            performance_data (dict): A dictionary containing performance data.
        
        Returns:
            dict: The updated user profile.
        """
        profile = self.get_user_profile(user_id)
        if not profile:
            return None
            
        profile["performance_history"].append(performance_data)
        
        # Adjust difficulty level based on performance
        if len(profile["performance_history"]) >= 3:
            recent_performance = profile["performance_history"][-3:]
            average_score = sum(p["score"] for p in recent_performance) / len(recent_performance)
            
            if average_score > 80:
                profile["difficulty_level"] = "hard"
            elif average_score < 50:
                profile["difficulty_level"] = "easy"
            else:
                profile["difficulty_level"] = "medium"
        
        return profile
        
    def get_recommendations(self, user_id):
        """
        Get recommendations for a user based on their performance.
        
        Args:
            user_id (str): The ID of the user.
        
        Returns:
            dict: A dictionary containing recommendations for the user.
        """
        profile = self.get_user_profile(user_id)
        if not profile:
            return {"recommendations": []}
            
        recommendations = []
        
        if profile["difficulty_level"] == "hard":
            recommendations.append("Consider advanced topics or challenges.")
        elif profile["difficulty_level"] == "easy":
            recommendations.append("Review foundational concepts and practice basic exercises.")
        else:
            recommendations.append("Continue with intermediate topics and exercises.")
        
        return {"recommendations": recommendations}
