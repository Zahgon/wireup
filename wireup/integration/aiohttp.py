from contextvars import ContextVar
from typing import Awaitable, Callable, Iterable, Optional, Protocol, Type

from aiohttp import web

import wireup
from wireup._annotations import InjectableDeclaration, injectable
from wireup.errors import WireupError
from wireup.ioc.container.async_container import ScopedAsyncContainer

_request_container: ContextVar[ScopedAsyncContainer] = ContextVar("_wireup_container")
_container_key = "wireup_container"


class _WireupHandler(Protocol):
    router: web.RouteTableDef


def route(fn: Callable[..., Awaitable[web.StreamResponse]]) -> Callable[[web.Request], Awaitable[web.StreamResponse]]:
    pass


@injectable(lifetime="scoped")
def aiohttp_request_factory() -> web.Request:
    """Provide the current aiohttp request as a dependency.

    Note that this requires the Wireup-aiohttp integration to be set up.
    """
    pass


def _inject_routes(container: wireup.AsyncContainer, app: web.Application, *, middleware_mode: bool) -> None:
    pass


async def _instantiate_class_based_handlers(
    container: wireup.AsyncContainer,
    app: web.Application,
    handlers: Iterable[Type[_WireupHandler]],
) -> None:
    pass


def _get_startup_event(
    container: wireup.AsyncContainer,
    handlers: Optional[Iterable[Type[_WireupHandler]]],
    *,
    middleware_mode: bool,
) -> Callable[[web.Application], Awaitable[None]]:
    pass


def setup(
    container: wireup.AsyncContainer,
    app: web.Application,
    handlers: Optional[Iterable[Type[_WireupHandler]]] = None,
    *,
    middleware_mode: bool = True,
) -> None:
    """Integrate Wireup with AIOHTTP.

    If you need access to `aiohttp.web.Request` in your injectables, add this module to the container's injectables.

    :param container: A Wireup async container.
    :param app: An AIOHTTP server application.
    :param handlers: A list of Wireup class-based handlers.
    See: https://maldoinc.github.io/wireup/latest/integrations/aiohttp/class_based_handlers/
    :param middleware_mode: If True, adds AIOHTTP middleware that exposes the scoped request container
        via `get_request_container`. Set to False to skip middleware and use context-seeded injection
        in route wrappers for better request-path performance.
    """
    pass


def get_app_container(app: web.Application) -> wireup.AsyncContainer:
    """Return the container associated with the given AIOHTTP application."""
    pass


def get_request_container() -> ScopedAsyncContainer:
    """When inside a request, returns the scoped container instance handling the current request.

    This requires setup(..., middleware_mode=True).
    """
    pass
