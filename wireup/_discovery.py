from __future__ import annotations

import importlib
import inspect
from pathlib import Path
from types import FunctionType, ModuleType
from typing import Any, Callable, Iterable

from wireup._annotations import AbstractDeclaration, InjectableDeclaration


def discover_wireup_registrations(
    injectable_modules: Iterable[ModuleType],
) -> tuple[list[AbstractDeclaration], list[InjectableDeclaration]]:
    pass


def _find_objects_in_module(module: ModuleType, predicate: Callable[[Any], bool]) -> set[type]:
    pass
