from typing import Dict, Any, List

from src.agents.base_agent import BaseAgent
from src.core.types import Event, EventType, User

class TrackerAgent(BaseAgent):
    """
    Agent responsible for tracking user progress.
    """
    def __init__(self, event_bus):
        super().__init__(event_bus)
        self.users: Dict[str, User] = {}
        
        self.subscribe(EventType.USER_CREATED, self.handle_event)
        self.subscribe(EventType.QUIZ_COMPLETED, self.handle_event)

    async def handle_event(self, event: Event):
        if event.type == EventType.USER_CREATED:
            self._create_user(event.payload)
        elif event.type == EventType.QUIZ_COMPLETED:
            await self._update_progress(event.payload)

    def _create_user(self, payload: Dict[str, Any]):
        user_id = payload.get("user_id")
        name = payload.get("name", f"User {user_id}")
        if user_id not in self.users:
            self.users[user_id] = User(id=user_id, name=name)

    async def _update_progress(self, payload: Dict[str, Any]):
        # For simplicity, assuming a single active user flow or ID is passed
        # In a real multi-user system, payload should have user_id
        user_id = payload.get("user_id", "1") # Default to "1" for this simple migration
        
        if user_id not in self.users:
             # Auto-create if not exists for resilience
             self.users[user_id] = User(id=user_id, name=f"User {user_id}")
             
        user = self.users[user_id]
        
        # Add result
        result = {
            "score": payload.get("score"),
            "total": payload.get("total"),
            "difficulty": payload.get("difficulty")
        }
        user.quizzes.append(result)
        
        # Update aggregate performance
        user.performance.total_score += result["score"]
        user.performance.total_quizzes += 1
        if user.performance.total_quizzes > 0:
            user.performance.average_score = user.performance.total_score / user.performance.total_quizzes

        await self.publish(EventType.PERFORMANCE_UPDATED, {
            "user_id": user.id,
            "performance": user.performance.model_dump(),
            "recent_score": result["score"]
        })
