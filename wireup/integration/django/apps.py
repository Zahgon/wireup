import functools
import importlib
import inspect
import warnings
from contextvars import ContextVar
from dataclasses import dataclass
from types import ModuleType
from typing import TYPE_CHECKING, Any, Awaitable, Callable, List, Optional, Union

import django
import django.urls
from django.apps import AppConfig, apps
from django.conf import settings
from django.http import HttpRequest, HttpResponse
from django.urls import URLPattern, URLResolver
from django.utils.decorators import sync_and_async_middleware

import wireup
from wireup import injectable
from wireup._decorators import inject_from_container
from wireup.errors import WireupError
from wireup.ioc.container.async_container import AsyncContainer, ScopedAsyncContainer, async_container_force_sync_scope
from wireup.ioc.container.base_container import BaseContainer
from wireup.ioc.container.sync_container import ScopedSyncContainer
from wireup.ioc.types import ConfigInjectionRequest
from wireup.ioc.util import get_valid_injection_annotated_parameters

if TYPE_CHECKING:
    from wireup.integration.django import WireupSettings


_request_container: ContextVar[BaseContainer] = ContextVar("_wireup_request_container")


@sync_and_async_middleware
def wireup_middleware(
    get_response: Callable[[HttpRequest], HttpResponse],
) -> Callable[[HttpRequest], Union[HttpResponse, Awaitable[HttpResponse]]]:
    pass


@injectable(lifetime="scoped")
def _django_request_factory() -> HttpRequest:
    pass


def get_request_container() -> Union[ScopedSyncContainer, ScopedAsyncContainer]:
    """When inside a request, returns the scoped container instance handling the current request."""
    pass


def get_app_container() -> AsyncContainer:
    """Return the container instance associated with the current django application."""
    pass


class WireupConfig(AppConfig):
    """Integrate wireup with Django."""

    name = "wireup"

    def __init__(self, app_name: str, app_module: Any) -> None:
        super().__init__(app_name, app_module)

    def ready(self) -> None:
        pass

    def _inject(self, resolver: URLResolver) -> None:
        pass

    def _inject_class_based_view(self, callback: Any) -> Any:
        pass


@dataclass(frozen=True)
class WireupSettings:
    """Class containing Wireup settings specific to Django."""

    service_modules: Optional[List[Union[str, ModuleType]]] = None
    """List of modules containing wireup injectable registrations."""

    injectables: Optional[List[Union[str, ModuleType]]] = None
    """List of modules containing wireup injectable registrations."""

    auto_inject_views: bool = True
    """Whether to automatically inject dependencies into Django views.

    When True (default), Wireup will automatically inject dependencies into all Django views.
    When False, you must use the @inject decorator explicitly on views that need injection.

    Set this to False if you want to use @inject explicitly across all views (useful when mixing
    core Django views with third-party views like Django REST framework).
    """
