import functools
from typing import Any, Callable, TypeVar

from wireup._decorators import inject_from_container, inject_from_container_unchecked
from wireup.errors import WireupError
from wireup.integration.django.apps import get_app_container, get_request_container
from wireup.ioc.util import hide_annotated_names

R = TypeVar("R")


def inject(func: Callable[..., Any]) -> Callable[..., Any]:
    pass


def inject_app(func: Callable[..., R]) -> Callable[..., R]:
    """Inject dependencies from the Django application container.

    This decorator is intended for non-request Django entry points such as
    management commands, signal handlers, checks, and other app-level callables.
    """
    pass
