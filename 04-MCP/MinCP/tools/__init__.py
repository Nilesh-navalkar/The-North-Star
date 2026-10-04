"""One module per tool group. To add yours: create tools/yours.py with a register(mcp) function,
then add it to MODULES below."""
from . import docs, tickets

MODULES = (docs, tickets)


def register_all(mcp) -> None:
    for module in MODULES:
        module.register(mcp)
