
import argparse
import sys
import xml.etree.ElementTree as ET
from lark import Lark, UnexpectedInput

from interpreter import evaluate, ConfigError


def build_xml(config: dict) -> ET.Element:
    root = ET.Element("config")
    for name, value in config.items():
        var_elem = ET.SubElement(root, "var", name=name)
        _build_xml_value(var_elem, value)
    return root


def _build_xml_value(parent: ET.Element, value: any) -> None:
    if isinstance(value, list):
        array_elem = ET.SubElement(parent, "array")
        for item in value:
            _build_xml_value(array_elem, item)
    else:
        val_elem = ET.SubElement(parent, "value")
        val_elem.text = str(value)


def main() -> None:
    parser = argparse.ArgumentParser(description="Config Language Translator")
    parser.add_argument("--output", required=True, help="Path to output XML")
    args = parser.parse_args()

    # Read from stdin
    input_text = sys.stdin.read()
    if not input_text.strip():
        print("Error: Empty input", file=sys.stderr)
        sys.exit(1)

    # Parse
    with open("src/grammar.lark", "r", encoding="utf-8") as f:
        grammar = f.read()
    parser = Lark(grammar, start="start", parser="lalr")

    try:
        tree = parser.parse(input_text)
        config = evaluate(tree)
    except UnexpectedInput as e:
        print(f"Syntax Error at line {e.line}, column {e.column}:", file=sys.stderr)
        print(e.get_context(input_text), file=sys.stderr)
        sys.exit(1)
    except ConfigError as e:
        print(f"Evaluation Error: {e}", file=sys.stderr)
        sys.exit(1)

    # Build XML
    xml_root = build_xml(config)
    tree = ET.ElementTree(xml_root)
    ET.indent(tree, space="    ")

    # Write to file
    with open(args.output, "wb") as f:
        tree.write(f, encoding="utf-8", xml_declaration=True)
    print(f"Successfully written to {args.output}")


if __name__ == "__main__":
    main()