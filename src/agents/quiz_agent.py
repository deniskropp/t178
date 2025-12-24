from typing import Dict, Any, List, Optional
import json

from src.agents.base_agent import BaseAgent
from src.core.types import Event, EventType, Quiz, Question

class QuizAgent(BaseAgent):
    """
    Agent responsible for managing quizzes (creation, starting, answering).
    """
    def __init__(self, event_bus):
        super().__init__(event_bus)
        self.quizzes: List[Quiz] = []
        self.current_quiz: Optional[Quiz] = None
        
        # Subscribe to relevant events
        self.subscribe(EventType.QUIZ_REQUESTED, self.handle_event)
        self.subscribe(EventType.ANSWER_SUBMITTED, self.handle_event)

    async def handle_event(self, event: Event):
        if event.type == EventType.QUIZ_REQUESTED:
            await self._create_quiz(event.payload)
        elif event.type == EventType.ANSWER_SUBMITTED:
            await self._process_answer(event.payload)

    async def _create_quiz(self, data: Dict[str, Any]):
        # Simulate quiz creation logic (simplified)
        quiz_id = str(len(self.quizzes) + 1)
        
        # In a real scenario, this might come from a DB or LLM
        questions_data = data.get("questions", [])
        questions = []
        for q in questions_data:
            questions.append(Question(**q))
            
        quiz = Quiz(
            id=quiz_id,
            title=data.get("title", "Untitled Quiz"),
            questions=questions,
            difficulty=data.get("difficulty", "medium"),
            total_questions=len(questions)
        )
        
        self.quizzes.append(quiz)
        self.current_quiz = quiz
        
        await self.publish(EventType.QUIZ_CREATED, {"quiz_id": quiz.id, "quiz": quiz.model_dump()})
        await self.publish(EventType.QUIZ_STARTED, {"quiz_id": quiz.id})

    async def _process_answer(self, payload: Dict[str, Any]):
        if not self.current_quiz:
            return

        question_id = int(payload.get("question_id"))
        answer = payload.get("answer")
        
        correct = False
        for q in self.current_quiz.questions:
            if q.id == question_id:
                q.answered = True
                q.correct = (q.correct_answer == answer)
                correct = q.correct
                if correct:
                    self.current_quiz.score += 1
                break
        
        # Check if quiz is complete
        all_answered = all(q.answered for q in self.current_quiz.questions)
        
        if all_answered:
            self.current_quiz.completed = True
            await self.publish(EventType.QUIZ_COMPLETED, {
                "quiz_id": self.current_quiz.id,
                "score": self.current_quiz.score,
                "total": self.current_quiz.total_questions,
                "difficulty": self.current_quiz.difficulty
            })
