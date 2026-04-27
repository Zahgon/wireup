import contextlib
from typing import (
    Any,
    AsyncIterator,
    Callable,
    Iterable,
    List,
    Optional,
    Tuple,
    Type,
    Union,
)

import fastapi
from fastapi import FastAPI, Request, WebSocket
from fastapi.routing import APIRoute, APIWebSocketRoute
from starlette.routing import BaseRoute
from typing_extensions import Protocol

from wireup import inject_from_container
from wireup._annotations import InjectableDeclaration
from wireup._decorators import inject_from_container_unchecked
from wireup.errors import WireupError
from wireup.integration.starlette import (
    WireupAsgiMiddleware,
    WireupTask,
    _expose_wireup_task,
    get_app_container,
    get_request_container,
    request_factory,
    websocket_factory,
)
from wireup.ioc.container.async_container import AsyncContainer
from wireup.ioc.types import AnyCallable
from wireup.ioc.util import (
    get_inject_annotated_parameters,
    hide_annotated_names,
    injection_requires_scope,
    is_wireup_injected,
)

__all__ = [
    "WireupRoute",
    "WireupTask",
    "get_app_container",
    "get_request_container",
    "inject",
    "request_factory",
    "setup",
    "websocket_factory",
]


class _ClassBasedHandlersProtocol(Protocol):
    router: fastapi.APIRouter


class WireupRoute(APIRoute):
    def __init__(self, path: str, endpoint: Callable[..., Any], **kwargs: Any) -> None:
        hide_annotated_names(endpoint)
        super().__init__(path=path, endpoint=endpoint, **kwargs)


def _inject_route_with_connection_context(
    *,
    container: AsyncContainer,
    target: AnyCallable,
    http_connection_param_name: Optional[str],
    remove_http_connection_from_arguments: bool,
    is_websocket_route: bool,
) -> AnyCallable:
    pass


def _ensure_http_connection_param(route: Union[APIRoute, APIWebSocketRoute]) -> Tuple[str, bool]:
    """Ensure FastAPI will pass the active connection and return param name + remove flag."""
    pass


def _inject_routes(
    container: AsyncContainer,
    routes: List[BaseRoute],
    *,
    is_using_asgi_middleware: bool,
) -> None:
    pass


async def _instantiate_class_based_route(
    app: FastAPI,
    container: AsyncContainer,
    cls: Type[_ClassBasedHandlersProtocol],
) -> None:
    pass


def _update_lifespan(
    app: FastAPI,
    class_based_routes: Optional[Iterable[Type[_ClassBasedHandlersProtocol]]] = None,
    *,
    is_using_asgi_middleware: bool,
) -> None:
    pass


def setup(
    container: AsyncContainer,
    app: FastAPI,
    *,
    class_based_handlers: Optional[Iterable[Type[_ClassBasedHandlersProtocol]]] = None,
    middleware_mode: bool = False,
) -> None:
    """Integrate Wireup with FastAPI.

    Setup performs the following:
    * Injects dependencies into HTTP and WebSocket routes.
    * Closes the Wireup container upon app shutdown using the lifespan context.

    :param container: An async container created via `wireup.create_async_container`.
    :param app: The FastAPI application to integrate with. Best practice is to call setup after routes are added.
    If setup is called earlier, ensure FastAPI lifespan runs before handling requests (for example, use TestClient as a
    context manager in tests).
    :param class_based_handlers: A list of class-based handlers to register.
    These classes must have a `router` attribute of type `fastapi.APIRouter`.
    Warning: Do not include these with fastapi directly.
    :param middleware_mode: If True, the container is exposed in fastapi middleware.
    Note, for this to work correctly, there should be no more middleware added after the call to this function.

    For more details, visit: https://maldoinc.github.io/wireup/latest/integrations/fastapi/
    """
    pass


inject = inject_from_container_unchecked(get_request_container, hide_annotated_names=True)
"""Inject dependencies into request-time FastAPI helpers.

Use this for non-route functions that still run during a request lifecycle, such as
custom decorators, dependency helper functions, and middleware helpers.
"""
