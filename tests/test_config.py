
import pytest
from lark import Lark
from src.interpreter import evaluate, ConfigError


@pytest.fixture
def parser():
    with open("src/grammar.lark", "r", encoding="utf-8") as f:
        grammar = f.read()
    return Lark(grammar, start="start", parser="lalr")


def test_variable_declaration(parser):
    tree = parser.parse("var PORT := 0x1F")
    config = evaluate(tree)
    assert config["PORT"] == "0x1F"


def test_array_and_nesting(parser):
    tree = parser.parse("var DATA := [ 0xA, [ 0xB, 0xC ] ]")
    config = evaluate(tree)
    assert config["DATA"] == ["0xA", ["0xB", "0xC"]]


def test_constant_evaluation(parser):
    tree = parser.parse("var A := 0xFF\nvar B := @{A}")
    config = evaluate(tree)
    assert config["B"] == "0xFF"


def test_undefined_variable(parser):
    tree = parser.parse("var B := @{UNDEFINED}")
    with pytest.raises(ConfigError):
        evaluate(tree)


def test_syntax_error(parser):
    with pytest.raises(Exception):
        parser.parse("var lowercase := 0x1")