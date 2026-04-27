from click import Group

from wireup import SyncContainer, inject_from_container


def _inject_commands(container: SyncContainer, group: Group) -> None:
    pass


def setup(container: SyncContainer, command: Group) -> None:
    """Integrate Wireup with Click by injecting dependencies into Click commands.

    :command: The Click command group to inject dependencies into
    """
    pass


def get_app_container(app: Group) -> SyncContainer:
    """Retrieve the Wireup container associated with a Click command group."""
    pass
