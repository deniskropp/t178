from typing import Dict, Any

from src.agents.base_agent import BaseAgent
from src.core.types import Event, EventType

class TutorAgent(BaseAgent):
    """
    Agent responsible for adaptive learning logic (Meta-Cognition).
    """
    def __init__(self, event_bus):
        super().__init__(event_bus)
        self.subscribe(EventType.PERFORMANCE_UPDATED, self.handle_event)

    async def handle_event(self, event: Event):
        if event.type == EventType.PERFORMANCE_UPDATED:
            await self._analyze_performance(event.payload)

    async def _analyze_performance(self, payload: Dict[str, Any]):
        user_id = payload.get("user_id")
        performance = payload.get("performance")
        recent_score = payload.get("recent_score", 0)
        
        recommendation = ""
        new_difficulty = "medium"
        
        # Simple adaptive logic
        if recent_score >= 3: # Assuming small quizzes
            new_difficulty = "hard"
            recommendation = "Excellent work! Moving to advanced challenges."
        elif recent_score <= 1:
            new_difficulty = "easy"
            recommendation = "Let's review the basics before moving on."
        else:
            new_difficulty = "medium"
            recommendation = "Good steady progress. Continuing with current level."
            
        await self.publish(EventType.RECOMMENDATION_READY, {
            "user_id": user_id,
            "recommendation": recommendation
        })
        
        await self.publish(EventType.DIFFICULTY_CHANGED, {
            "user_id": user_id,
            "difficulty": new_difficulty
        })
