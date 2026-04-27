from __future__ import annotations

from contextvars import ContextVar, Token
from threading import Lock
from typing import TYPE_CHECKING, Any, Callable

from celery.signals import task_postrun, task_prerun, worker_process_shutdown, worker_shutdown

from wireup._decorators import inject_from_container_unchecked
from wireup.errors import WireupError
from wireup.ioc.util import hide_annotated_names

if TYPE_CHECKING:
    from celery import Celery
    from celery.app.task import Task

    from wireup.ioc.container.sync_container import ScopedSyncContainer, SyncContainer

_task_container_ctx: ContextVar[ScopedSyncContainer] = ContextVar("wireup_celery_task_container")
_active_task_scopes: dict[str, tuple[Any, Token[ScopedSyncContainer]]] = {}
_active_task_scopes_lock = Lock()


def _mark_task_as_injected(target: Any) -> Any:
    pass


def _inject_task_function(fn: Callable[..., Any]) -> Callable[..., Any]:
    pass


def inject(target: Any) -> Any:
    """Inject dependencies into a Celery task function or task instance.

    Use this decorator on every task that needs Wireup dependency injection.
    """
    pass


def get_app_container(app: Celery) -> SyncContainer:
    """Return the container associated with the given Celery application."""
    pass


def get_task_container() -> ScopedSyncContainer:
    """Return the scoped container handling the current task execution."""
    pass


def _is_wireup_injected_task(task: Task) -> bool:
    pass


def setup(container: SyncContainer, app: Celery) -> None:
    """Integrate Wireup with Celery.

    Setup stores the app container and manages task scope context via Celery task lifecycle signals.
    Tasks must be decorated with `@wireup.integration.celery.inject` to use dependency injection.
    """
    pass
