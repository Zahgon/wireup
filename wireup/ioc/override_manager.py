from __future__ import annotations

import sys
import warnings
from collections import defaultdict
from contextlib import contextmanager
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Iterator

from wireup.errors import UnknownOverrideRequestedError
from wireup.ioc.factory_compiler import CompiledFactory, FactoryCompiler
from wireup.ioc.types import get_container_object_id

if TYPE_CHECKING:
    from collections.abc import Callable

    from wireup.ioc.types import ContainerObjectIdentifier, InjectableOverride, Qualifier


@dataclass(**({"slots": True} if sys.version_info >= (3, 10) else {}))
class _OverrideFrame:
    new_value: Any
    original_factory: CompiledFactory
    original_scoped_factory: CompiledFactory


@dataclass(**({"slots": True} if sys.version_info >= (3, 10) else {}))
class _GetActiveOverrideResult:
    found: bool
    value: Any


class OverrideManager:
    """Enables overriding of injectables registered with the container."""

    def __init__(
        self,
        is_valid_override: Callable[[type, Qualifier], bool],
        factory_compiler: FactoryCompiler,
        scoped_factory_compiler: FactoryCompiler,
    ) -> None:
        self.__is_valid_override = is_valid_override
        self._factory_compiler = factory_compiler
        self._scoped_factory_compiler = scoped_factory_compiler
        self._original_factories: dict[ContainerObjectIdentifier, list[_OverrideFrame]] = defaultdict(list)

    def _compiler_override_obj_id(
        self,
        compiler: FactoryCompiler,
        obj_id: ContainerObjectIdentifier,
        new: Callable[[Any], Any],
        *,
        is_async: bool = False,
    ) -> None:
        pass

    def _compiler_restore_obj_id(
        self,
        compiler: FactoryCompiler,
        obj_id: ContainerObjectIdentifier,
        original: CompiledFactory,
    ) -> None:
        compiler.factories[obj_id] = original

    def set(self, target: type, new: Any, qualifier: Qualifier | None = None) -> None:
        """Override the `target` injectable with `new`.

        Future requests to inject `target` will result in `new` being injected.

        :param target: The target injectable to override.
        :param qualifier: The qualifier of the injectable to override. Set this if injectable is registered
        with the qualifier parameter set to a value.
        :param new: The new object to be injected instead of `target`.
        """
        pass

    def _restore_factory_methods(self, target: type, qualifier: Qualifier | None) -> None:
        """Restore original factory methods after override is removed."""
        obj_id = get_container_object_id(target, qualifier)

        if obj_id not in self._original_factories:
            return

        override_frame = self._original_factories[obj_id].pop()

        self._compiler_restore_obj_id(
            compiler=self._factory_compiler,
            obj_id=obj_id,
            original=override_frame.original_factory,
        )
        self._compiler_restore_obj_id(
            compiler=self._scoped_factory_compiler,
            obj_id=obj_id,
            original=override_frame.original_scoped_factory,
        )

    def _get_active_override(self, container_object_identifier: ContainerObjectIdentifier) -> _GetActiveOverrideResult:
        """Get current active override or None if not found."""
        pass

    def delete(self, target: type, qualifier: Qualifier | None = None) -> None:
        """Clear active override for the `target` injectable."""
        obj_id = get_container_object_id(target, qualifier)
        self._restore_factory_methods(target, qualifier)
        if not self._original_factories[obj_id]:
            del self._original_factories[obj_id]

    def clear(self) -> None:
        """Clear active injectable overrides."""
        pass

    @contextmanager
    def injectable(self, target: type, new: Any, qualifier: Qualifier | None = None) -> Iterator[None]:
        """Override the `target` injectable with `new` for the duration of the context manager.

        Future requests to inject `target` will result in `new` being injected.

        :param target: The target injectable to override.
        :param qualifier: The qualifier of the injectable to override. Set this if injectable is registered
        with the qualifier parameter set to a value.
        :param new: The new object to be injected instead of `target`.
        """
        try:
            self.set(target, new, qualifier)
            yield
        finally:
            self.delete(target, qualifier)

    @contextmanager
    def injectables(self, overrides: list[InjectableOverride]) -> Iterator[None]:
        """Override a number of injectables with new for the duration of the context manager."""
        pass

    @contextmanager
    def service(self, target: type, new: Any, qualifier: Qualifier | None = None) -> Iterator[None]:
        """Override the `target` injectable with `new` for the duration of the context manager.

        Future requests to inject `target` will result in `new` being injected.

        :param target: The target injectable to override.
        :param qualifier: The qualifier of the injectable to override. Set this if injectable is registered
        with the qualifier parameter set to a value.
        :param new: The new object to be injected instead of `target`.
        """
        pass

    @contextmanager
    def services(self, overrides: list[InjectableOverride]) -> Iterator[None]:
        """Override a number of injectables with new for the duration of the context manager."""
        pass
