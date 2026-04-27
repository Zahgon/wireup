from __future__ import annotations

import warnings
from types import ModuleType
from typing import Any, Iterable, TypeVar

from wireup._annotations import AbstractDeclaration, InjectableDeclaration
from wireup._discovery import discover_wireup_registrations
from wireup.errors import WireupError
from wireup.ioc.configuration import ConfigStore
from wireup.ioc.container.async_container import AsyncContainer, ScopedAsyncContainer
from wireup.ioc.container.base_container import BaseContainer
from wireup.ioc.container.sync_container import ScopedSyncContainer, SyncContainer
from wireup.ioc.factory_compiler import FactoryCompiler
from wireup.ioc.override_manager import OverrideManager
from wireup.ioc.registry import ContainerRegistry

_ContainerT = TypeVar("_ContainerT", bound=BaseContainer)


def _create_container(  # noqa: PLR0913
    klass: type[_ContainerT],
    *,
    service_modules: Iterable[ModuleType] | None = None,
    services: Iterable[Any] | None = None,
    parameters: dict[str, Any] | None = None,
    config: dict[str, Any] | None = None,
    injectables: list[Any] | None = None,
    concurrent_scoped_access: bool = False,
) -> _ContainerT:
    """Create a Wireup container.

    :param service_modules: Deprecated: Use injectables instead.
        This is a list of top-level modules containing services registered
        with `@injectable` or `@abstract`. Wireup will recursively scan the modules and register services found in them.
    :param services: Deprecated: Use injectables instead.
        A list of classes or functions decorated with `@injectable` or `@abstract` to register with the
        container instance. Use this when you want to explicitly list services.
    :param parameters: Deprecated. Parameters was renamed to config, use that instead.
    :param config: Configuration to expose to the container. Injectables or factories can
        request config via the `Inject(config="name")` annotation.
    :param injectables: A list of classes or functions decorated with `@injectable` or `@abstract` or modules containing
        injectables to register with the container instance.
    :param concurrent_scoped_access: Indicates whether the scoped container will be accessed concurrently.
        If True, the container will use locking to ensure concurrency safety when resolving scoped dependencies.
        This is useful when multiple concurrent tasks need to share the same scope.
        If False (default), no locking is used for scoped dependencies, which improves performance but assumes
        the scope is accessed by a single thread or asyncio task (e.g. standard web request).
        See: https://maldoinc.github.io/wireup/latest/lifetimes_and_scopes/#concurrent-access
    :raises WireupError: Raised if the dependencies cannot be fully resolved.
    """
    pass


def _merge_definitions(
    service_modules: Iterable[ModuleType] | None = None,
    services: Iterable[Any] | None = None,
) -> tuple[list[AbstractDeclaration], list[InjectableDeclaration]]:
    pass


def create_sync_container(  # noqa: PLR0913
    service_modules: list[ModuleType] | None = None,
    services: list[Any] | None = None,
    parameters: dict[str, Any] | None = None,
    *,
    config: dict[str, Any] | None = None,
    injectables: list[Any] | None = None,
    concurrent_scoped_access: bool = False,
) -> SyncContainer:
    """Create a synchronous Wireup container.

    See the documentation for more details:
    https://maldoinc.github.io/wireup/latest/container/

    :param config: Configuration to expose to the container. Injectables or factories can
        request config via the `Inject(config="name")` annotation.
    :param injectables: A list of classes or functions decorated with `@injectable` or `@abstract` or modules containing
        injectables to register with the container instance.
    :param service_modules: Deprecated: Use injectables instead.
    :param services: Deprecated: Use injectables instead.
    :param parameters: Deprecated. Parameters was renamed to config, use that instead.
    :param concurrent_scoped_access: Indicates whether the scoped container will be accessed concurrently.
        If True, the container will use locking to ensure concurrency safety when resolving scoped dependencies.
        This is useful when multiple concurrent tasks need to share the same scope.
        If False (default), no locking is used for scoped dependencies, which improves performance but assumes
        the scope is accessed by a single thread or asyncio task (e.g. standard web request).
        See: https://maldoinc.github.io/wireup/latest/lifetimes_and_scopes/#concurrent-access
    :raises WireupError: Raised if the dependencies cannot be fully resolved.
    """
    pass


def create_async_container(  # noqa: PLR0913
    service_modules: list[ModuleType] | None = None,
    services: list[Any] | None = None,
    parameters: dict[str, Any] | None = None,
    *,
    config: dict[str, Any] | None = None,
    injectables: list[Any] | None = None,
    concurrent_scoped_access: bool = False,
) -> AsyncContainer:
    """Create an asynchronous Wireup container.

    See the documentation for more details:
    https://maldoinc.github.io/wireup/latest/container/

    :param config: Configuration to expose to the container. Injectables or factories can
        request config via the `Inject(config="name")` annotation.
    :param injectables: A list of classes or functions decorated with `@injectable` or `@abstract` or modules containing
        injectables to register with the container instance.
    :param service_modules: Deprecated: Use injectables instead.
    :param services: Deprecated: Use injectables instead.
    :param parameters: Deprecated. Parameters was renamed to config, use that instead.
    :param concurrent_scoped_access: Indicates whether the scoped container will be accessed concurrently.
        If True, the container will use locking to ensure concurrency safety when resolving scoped dependencies.
        This is useful when multiple concurrent tasks need to share the same scope.
        If False (default), no locking is used for scoped dependencies, which improves performance but assumes
        the scope is accessed by a single thread or asyncio task (e.g. standard web request).
        See: https://maldoinc.github.io/wireup/latest/lifetimes_and_scopes/#concurrent-access
    :raises WireupError: Raised if the dependencies cannot be fully resolved.
    """
    pass
