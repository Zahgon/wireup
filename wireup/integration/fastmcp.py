from __future__ import annotations

from typing import TYPE_CHECKING, Any

from wireup.integration.starlette import get_app_container, get_request_container
from wireup.integration.starlette import inject as starlette_inject
from wireup.integration.starlette import setup as setup_starlette

if TYPE_CHECKING:
    from wireup.ioc.container.async_container import AsyncContainer

__all__ = ["get_app_container", "get_request_container", "inject", "setup"]


def setup(container: AsyncContainer, mcp: Any) -> None:
    """Integrate Wireup with a FastMCP instance."""
    pass


inject = starlette_inject
"""Inject dependencies into FastMCP tools running over HTTP transports.
"""
