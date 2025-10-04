"""Simple domain event bus to support observer pattern."""
from __future__ import annotations

from collections import defaultdict
from typing import Any, Callable, DefaultDict, Iterable

EventHandler = Callable[[Any], None]


class EventBus:
    """In-process synchronous event dispatcher."""

    def __init__(self) -> None:
        self._subscribers: DefaultDict[str, list[EventHandler]] = defaultdict(list)

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        if handler not in self._subscribers[event_name]:
            self._subscribers[event_name].append(handler)

    def unsubscribe(self, event_name: str, handler: EventHandler) -> None:
        if handler in self._subscribers[event_name]:
            self._subscribers[event_name].remove(handler)

    def publish(self, event_name: str, payload: Any) -> None:
        for handler in self._subscribers[event_name]:
            handler(payload)

    def listeners(self, event_name: str) -> Iterable[EventHandler]:
        return tuple(self._subscribers[event_name])


event_bus = EventBus()
