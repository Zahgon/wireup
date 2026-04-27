from __future__ import annotations

from typing import TYPE_CHECKING

from wireup.errors import ContainerCloseError, WireupError

if TYPE_CHECKING:
    from types import TracebackType

    from wireup.ioc.types import ExitStack


_CONTAINER_CLOSE_ERR = "The following exceptions were raised while closing of container"


def clean_exit_stack(
    exit_stack: ExitStack,
    exc_val: BaseException | None = None,
    exc_tb: TracebackType | None = None,
) -> None:
    pass


async def async_clean_exit_stack(
    exit_stack: ExitStack,
    exc_val: BaseException | None = None,
    exc_tb: TracebackType | None = None,
) -> None:
    pass


def maybe_raise_exc(
    *,
    exc_val: BaseException | None = None,
    exc_tb: TracebackType | None = None,
    container_close_errors: list[Exception] | None = None,
) -> None:
    pass
