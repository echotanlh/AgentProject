import importlib
import inspect
import pkgutil
from collections.abc import Callable
from types import ModuleType

from . import core

Tool = Callable[..., str]
_INFRASTRUCTURE_MODULES = {"core", "registry"}


def _tool_functions(module: ModuleType) -> dict[str, Tool]:
    functions: dict[str, Tool] = {}
    for name, function in inspect.getmembers(module, inspect.isfunction):
        description = getattr(function, core.TOOL_DESCRIPTION_ATTRIBUTE, None)
        if description is not None and function.__module__ == module.__name__:
            functions[name] = function
    return functions


def discover_tools() -> dict[str, Tool]:
    """Load each tool module and return its decorated functions by name."""
    tools: dict[str, Tool] = {}
    package = importlib.import_module(__package__)
    modules = sorted(
        module.name
        for module in pkgutil.iter_modules(package.__path__)
        if module.name not in _INFRASTRUCTURE_MODULES and not module.name.startswith("_")
    )

    for module_name in modules:
        module = importlib.import_module(f"{__package__}.{module_name}")
        for name, function in _tool_functions(module).items():
            if name in tools:
                raise ValueError(f"Duplicate tool name discovered: {name}")
            tools[name] = function
    return tools


def format_tool_descriptions(tools: dict[str, Tool]) -> str:
    """Create the tool list included in the agent's system prompt."""
    descriptions = []
    for name, function in tools.items():
        description = getattr(function, core.TOOL_DESCRIPTION_ATTRIBUTE)
        descriptions.append(f"- `{name}{inspect.signature(function)}`: {description}")
    return "\n".join(descriptions) if descriptions else "- 当前没有可用工具。"
