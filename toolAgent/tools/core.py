from collections.abc import Callable
from typing import TypeVar

F = TypeVar("F", bound=Callable[..., str])
TOOL_DESCRIPTION_ATTRIBUTE = "__agent_tool_description__"


def tool(description: str) -> Callable[[F], F]:
    def decorate(function: F) -> F:
        setattr(function, TOOL_DESCRIPTION_ATTRIBUTE, description)
        return function

    return decorate
