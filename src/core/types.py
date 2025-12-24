from enum import Enum
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class EventType(str, Enum):
    # User Events
    USER_CREATED = "USER_CREATED"
    
    # Quiz Events
    QUIZ_REQUESTED = "QUIZ_REQUESTED"
    QUIZ_CREATED = "QUIZ_CREATED"
    QUIZ_STARTED = "QUIZ_STARTED"
    ANSWER_SUBMITTED = "ANSWER_SUBMITTED"
    QUIZ_COMPLETED = "QUIZ_COMPLETED"
    
    # Tutor/Adaptive Events
    PERFORMANCE_UPDATED = "PERFORMANCE_UPDATED"
    RECOMMENDATION_READY = "RECOMMENDATION_READY"
    DIFFICULTY_CHANGED = "DIFFICULTY_CHANGED"

class Event(BaseModel):
    type: EventType
    payload: Dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=datetime.now)

class Question(BaseModel):
    id: int
    text: str
    options: List[str]
    correct_answer: str
    answered: bool = False
    correct: bool = False

class Quiz(BaseModel):
    id: str
    title: str
    questions: List[Question]
    difficulty: str
    completed: bool = False
    score: int = 0
    total_questions: int = 0

class UserPerformance(BaseModel):
    total_score: float = 0
    total_quizzes: int = 0
    average_score: float = 0

class User(BaseModel):
    id: str
    name: str
    quizzes: List[Dict[str, Any]] = Field(default_factory=list) # Stores historical quiz results
    performance: UserPerformance = Field(default_factory=UserPerformance)
    learning_style: str = "visual"
    difficulty_level: str = "medium"
