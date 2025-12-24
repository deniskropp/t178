import asyncio
from typing import Dict, Any, Optional

from src.core.event_bus import EventBus
from src.core.types import EventType, Event
from src.agents.quiz_agent import QuizAgent
from src.agents.tracker_agent import TrackerAgent
from src.agents.tutor_agent import TutorAgent

class Orchestrator:
    """
    The main coordinator (Gen 5 Meta-Controller).
    It initializes agents and manages the global event loop.
    """
    def __init__(self):
        self.event_bus = EventBus()
        self.quiz_agent = QuizAgent(self.event_bus)
        self.tracker_agent = TrackerAgent(self.event_bus)
        self.tutor_agent = TutorAgent(self.event_bus)
        
        # Local state storage for synchronous QML return values (bridging)
        self._last_created_user_id: Optional[str] = None
        self._last_created_quiz_id: Optional[str] = None
        self._last_quiz_progress: Optional[str] = None
        self._last_recommendations: Optional[str] = None

        # Subscribe to capture data for sync returns
        self.event_bus.subscribe(EventType.QUIZ_CREATED, self._on_quiz_created)
        self.event_bus.subscribe(EventType.RECOMMENDATION_READY, self._on_recommendation_ready)
        
    async def _on_quiz_created(self, event: Event):
        self._last_created_quiz_id = str(event.payload.get("quiz_id"))

    async def _on_recommendation_ready(self, event: Event):
        import json
        self._last_recommendations = json.dumps({"recommendations": [event.payload.get("recommendation")]})

    # Public API for Frontend (Async wrappers)
    
    async def create_user(self, user_id: str) -> str:
        await self.event_bus.publish(Event(type=EventType.USER_CREATED, payload={"user_id": user_id}))
        return user_id

    async def create_quiz(self, quiz_data: Dict[str, Any]) -> str:
        self._last_created_quiz_id = None # Reset
        await self.event_bus.publish(Event(type=EventType.QUIZ_REQUESTED, payload=quiz_data))
        # Wait a bit for the async event to process (simplified synchronization)
        await asyncio.sleep(0.05) 
        return self._last_created_quiz_id or ""

    async def start_quiz(self, quiz_id: str) -> str:
        # In this event-driven model, creating it auto-starts it in QuizAgent
        return quiz_id

    async def submit_answer(self, question_id: str, answer: str) -> bool:
        await self.event_bus.publish(Event(type=EventType.ANSWER_SUBMITTED, payload={
            "question_id": question_id, 
            "answer": answer
        }))
        # In a real async UI, we wouldn't need to return success immediately
        # But for QML bridge, we assume success or query state
        return True

    async def get_progress(self) -> str:
        import json
        if self.quiz_agent.current_quiz:
             q = self.quiz_agent.current_quiz
             return json.dumps({
                 "completed": sum(1 for x in q.questions if x.answered), 
                 "total": q.total_questions, 
                 "score": q.score
             })
        return json.dumps({"completed": 0, "total": 0, "score": 0})
        
    async def get_recommendations(self, user_id: str) -> str:
        # Recommendations are pushing via events now, but we check last stored
        return self._last_recommendations or json.dumps({"recommendations": ["Keep learning!"]})
