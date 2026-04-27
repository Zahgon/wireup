from typing import Optional

from flask import Flask, g

from wireup._decorators import inject_from_container
from wireup.ioc.container.sync_container import ScopedSyncContainer, SyncContainer


def _inject_views(container: SyncContainer, app: Flask) -> None:
    pass


def setup(container: SyncContainer, app: Flask) -> None:
    """Integrate Wireup with Flask.

    Setup performs the following:
    * Injects dependencies into Flask views.
    * Creates a new container scope for each request, with a scoped lifetime matching the request duration.
    """
    pass


def get_app_container(app: Flask) -> SyncContainer:
    """Return the container associated with the given application."""
    pass


def get_request_container() -> ScopedSyncContainer:
    """Return the container handling the current request."""
    pass
