from __future__ import annotations

from typing import TYPE_CHECKING, Any

from wireup import SyncContainer, inject_from_container

if TYPE_CHECKING:
    from typer import Typer


def _inject_callback(container: SyncContainer, callback: Any) -> Any:
    pass


def _inject_typer(container: SyncContainer, app: Typer) -> None:
    pass


def setup(container: SyncContainer, app: Typer) -> None:
    """Integrate Wireup with Typer by injecting dependencies into command callbacks."""
    pass


def get_app_container(app: Typer) -> SyncContainer:
    """Return the container associated with the given Typer application."""
    pass
