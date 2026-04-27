from __future__ import annotations

import asyncio
import sys
import threading
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Callable

from wireup.codegen import Codegen
from wireup.errors import WireupError
from wireup.ioc.types import (
    GENERATOR_CALLABLE_TYPES,
    CallableType,
    ConfigInjectionRequest,
    TemplatedString,
    get_container_object_id,
)
from wireup.util import format_name

if TYPE_CHECKING:
    from wireup.ioc.container.base_container import BaseContainer
    from wireup.ioc.registry import ContainerRegistry, InjectableFactory
    from wireup.ioc.types import ContainerObjectIdentifier, Qualifier


@dataclass(**({"slots": True} if sys.version_info >= (3, 10) else {}))
class CompiledFactory:
    factory: Callable[[BaseContainer], Any]
    is_async: bool


_CONTAINER_SCOPE_ERROR_MSG = (
    "Scope mismatch: Cannot resolve {lifetime} injectable {fmt_klass} "
    "from the root container. "
    "Only Singleton injectables can be resolved without a scope. "
    "To resolve {lifetime} injectables, you must create a scope.\n"
    "See: https://maldoinc.github.io/wireup/latest/lifetimes_and_scopes/"
)

_WIREUP_GENERATED_FACTORY_NAME = "_wireup_factory"
_SENTINEL = object()


def _create_sync_singleton_instance_factory(value: Any) -> Callable[[BaseContainer], Any]:
    pass


def _create_async_singleton_instance_factory(value: Any) -> Callable[[BaseContainer], Any]:
    pass


@dataclass
class GetFactoryResult:
    source: str
    is_async: bool
    needs_global_lock: bool
    config_dependencies: dict[str, Any]


class FactoryCompiler:
    __slots__ = (
        "_concurrent_scoped_access",
        "_is_scoped_container",
        "_registry",
        "factories",
    )

    def __init__(
        self,
        registry: ContainerRegistry,
        *,
        is_scoped_container: bool,
        concurrent_scoped_access: bool = False,
    ) -> None:
        self._registry = registry
        self._is_scoped_container = is_scoped_container
        self._concurrent_scoped_access = concurrent_scoped_access
        self.factories: dict[ContainerObjectIdentifier, CompiledFactory] = {}

    def compile(self, copy_singletons_from: FactoryCompiler | None = None) -> None:
        pass

    def _get_factory_code(  # noqa: C901, PLR0915
        self,
        factory: InjectableFactory,
        lifetime: str,
        *,
        is_interface: bool,
        enable_factory_replacement: bool,
    ) -> GetFactoryResult:
        pass

    def _compile_and_create_function(
        self, factory: InjectableFactory, impl: type, qualifier: Qualifier | None
    ) -> CompiledFactory:
        pass

    @staticmethod
    def _create_scope_mismatch_error_factory(
        impl: type,
        qualifier: Qualifier | None,
        lifetime: str,
    ) -> Callable[[BaseContainer], Any]:
        pass
