#!/usr/bin/env python3
"""
Main Application for AI Tutoring System

This module initializes and runs the AI Tutoring System.
"""

import sys
import os


import asyncio
from PySide6.QtWidgets import QApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QObject, Slot, Signal, Property

from src.orchestration.orchestrator import Orchestrator

class Backend(QObject):
    def __init__(self):
        super().__init__()
        # Initialize the Gen 5 Orchestrator
        self.orchestrator = Orchestrator()
        
        # Helper to run async methods from sync QML slots
        self._loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self._loop)

    def _run_async(self, coro):
        return self._loop.run_until_complete(coro)

    @Slot(str, result=str)
    def createUser(self, user_id):
        return self._run_async(self.orchestrator.create_user(user_id))
        
    @Slot(str, result=str)
    def createQuiz(self, quiz_data):
        import json
        return self._run_async(self.orchestrator.create_quiz(json.loads(quiz_data)))
        
    @Slot(str, result=str)
    def startQuiz(self, quiz_id):
        return self._run_async(self.orchestrator.start_quiz(quiz_id))
        
    @Slot(str, str, result=bool)
    def submitAnswer(self, question_id, answer):
        return self._run_async(self.orchestrator.submit_answer(question_id, answer))
        
    @Slot(result=str)
    def getProgress(self):
        return self._run_async(self.orchestrator.get_progress())
        
    @Slot(str, str, result=str)
    def addQuizResult(self, user_id, quiz_result):
        # Legacy support: In Gen 5, results are tracked via events automatically.
        # This implementation simply acknowledges the call.
        return user_id
        
    @Slot(str, result=str)
    def getUserProgress(self, user_id):
        # Simplified: Return empty or basic stats as deeper integration 
        # would require querying TrackerAgent's state asynchronously.
        return "{}"
        
    @Slot(str, result=str)
    def getPerformanceMetrics(self, user_id):
         return "{}"
        
    @Slot(str, str, result=str)
    def createUserProfile(self, user_id, initial_data):
        # Handled by TutorAgent via events implicitly in full system
        return user_id
        
    @Slot(str, str, result=str)
    def updatePerformance(self, user_id, performance_data):
        return user_id
        
    @Slot(str, result=str)
    def getRecommendations(self, user_id):
        return self._run_async(self.orchestrator.get_recommendations(user_id))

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