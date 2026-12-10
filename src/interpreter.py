"""Interpreter module for the educational configuration language."""
from typing import Any, Dict
from lark import Transformer, Tree, Token
from lark.exceptions import VisitError


class ConfigError(Exception):
    """Custom exception for configuration syntax errors."""


class ConfigInterpreter(Transformer):

    def __init__(self) -> None:
        super().__init__()
        self.env: Dict[str, Any] = {}

    def var_decl(self, items: list) -> None:
        name = str(items[0])
        value = items[1]
        self.env[name] = value
        return None

    def eval_expr(self, items: list) -> Any:
        name = str(items[0])
        if name not in self.env:
            raise ConfigError(f"Undefined variable: {name}")
        return self.env[name]

    def array(self, items: list) -> list:
        return list(items)

    def number(self, items: list) -> str:
        return str(items[0])

    def name(self, items: list) -> str:
        return str(items[0])


def evaluate(tree: Tree) -> Dict[str, Any]:
    interpreter = ConfigInterpreter()
    try:
        interpreter.transform(tree)
    except VisitError as e:
        # Lark wraps exceptions raised in callbacks into VisitError.
        # We extract and raise our custom ConfigError directly.
        if isinstance(e.orig_exc, ConfigError):
            raise e.orig_exc from e
        raise
    return interpreter.env