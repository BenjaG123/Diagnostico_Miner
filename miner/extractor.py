import ast
import logging

import javalang

from splitter import split_identifier

log = logging.getLogger(__name__)


def extract_python_words(filepath: str) -> list[str]:
    words = []
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            source = f.read()
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                words.extend(split_identifier(node.name))
    except SyntaxError:
        pass
    except Exception as e:
        log.debug(f"Python parse error in {filepath}: {e}")
    return words


def extract_java_words(filepath: str) -> list[str]:
    words = []
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            source = f.read()
        tree = javalang.parse.parse(source)
        for _, node in tree.filter(javalang.tree.MethodDeclaration):
            words.extend(split_identifier(node.name))
    except javalang.parser.JavaSyntaxError:
        pass
    except Exception as e:
        log.debug(f"Java parse error in {filepath}: {e}")
    return words
