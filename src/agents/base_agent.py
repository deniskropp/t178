from abc import ABC, abstractmethod
from typing import Dict, Any, Awaitable

from src.core.event_bus import EventBus
from src.core.types import Event, EventType

class BaseAgent(ABC):
    """
    Base class for all agents in the system.
    """
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus

    async def publish(self, event_type: EventType, payload: Dict[str, Any]):
        """
        Helper to publish an event.
        """
        event = Event(type=event_type, payload=payload)
        await self.event_bus.publish(event)
    
    def subscribe(self, event_type: EventType, handler):
        """
        Helper to subscribe to an event.
        """
        self.event_bus.subscribe(event_type, handler)

    @abstractmethod
    async def handle_event(self, event: Event):
        """
        Process incoming events.
        """
        pass
