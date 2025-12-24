import asyncio
from collections import defaultdict
from typing import Callable, Dict, List, Any, Awaitable

from src.core.types import Event, EventType

class EventBus:
    """
    A simple asynchronous event bus for agent communication.
    """
    def __init__(self):
        self._subscribers: Dict[EventType, List[Callable[[Event], Awaitable[None]]]] = defaultdict(list)

    def subscribe(self, event_type: EventType, callback: Callable[[Event], Awaitable[None]]):
        """
        Subscribe to an event type.
        """
        self._subscribers[event_type].append(callback)

    def unsubscribe(self, event_type: EventType, callback: Callable[[Event], Awaitable[None]]):
        """
        Unsubscribe from an event type.
        """
        if event_type in self._subscribers and callback in self._subscribers[event_type]:
            self._subscribers[event_type].remove(callback)

    async def publish(self, event: Event):
        """
        Publish an event to all subscribers.
        """
        if event.type in self._subscribers:
            # Execute callbacks concurrently
            await asyncio.gather(
                *[callback(event) for callback in self._subscribers[event.type]]
            )
