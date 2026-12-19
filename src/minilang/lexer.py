import re
from dataclasses import dataclass
from enum import Enum, auto

def classify_string_or_number(s):
    try:
        int(s)
        return "int"
    except ValueError:
        pass
    try:
        float(s)
        return "float"
    except ValueError:
        return "string"

class TokenType(Enum):

    NUMBER = auto()
    STRING = auto()
    IDENTIFIER = auto()
    EOF = auto()

    # keywords
    MINT = auto()
    SPILL = auto()
    OTHERWISE = auto()
    JUDGE = auto()
    CYCLE = auto()
    RECIPE = auto()
    SERVE = auto()

    # assignment operators
    EQUALS = auto()
    PLUS_EQUALS = auto()
    MINUS_EQUALS = auto()
    MULTIPLY_EQUALS = auto()
    DIVIDE_EQUALS = auto()

    # arithmetic operators
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    MODULO = auto()
    POWER = auto()

    # comparison operators
    EQUAL_EQUAL = auto()
    NOT_EQUAL = auto()
    GREATER_THAN = auto()
    LESS_THAN = auto()
    GREATER_EQUAL = auto()
    LESS_EQUAL = auto()

    # other symbols
    SEMICOLON = auto()
    COMMA = auto()
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()
    LEFT_BRACE = auto()
    RIGHT_BRACE = auto()
    COMMENT = auto()

    # logic
    AND = auto()
    OR = auto()
    NOT = auto()

@dataclass
class Token:
    type: TokenType
    value: object
    line: int
    column: int

with open("examples/tokentest.mini", "r") as f:
    code = f.read()

keywordList = []
tokens = []

grammar = {
    "mint": TokenType.MINT,
    "spill": TokenType.SPILL,
    "otherwise": TokenType.OTHERWISE,
    "judge": TokenType.JUDGE,
    "cycle": TokenType.CYCLE,
    "recipe": TokenType.RECIPE,
    "serve": TokenType.SERVE,
    "=": TokenType.EQUALS,
    "+=": TokenType.PLUS_EQUALS,
    "-=": TokenType.MINUS_EQUALS,
    "*=": TokenType.MULTIPLY_EQUALS,
    "/=": TokenType.DIVIDE_EQUALS,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.MULTIPLY,
    "/": TokenType.DIVIDE,
    "%": TokenType.MODULO,
    "**": TokenType.POWER,
    "==": TokenType.EQUAL_EQUAL,
    "!=": TokenType.NOT_EQUAL,
    ">": TokenType.GREATER_THAN,
    "<": TokenType.LESS_THAN,
    ">=": TokenType.GREATER_EQUAL,
    "<=": TokenType.LESS_EQUAL,
    ";": TokenType.SEMICOLON,
    ",": TokenType.COMMA,
    "(": TokenType.LEFT_PAREN,
    ")": TokenType.RIGHT_PAREN,
    "{": TokenType.LEFT_BRACE,
    "}": TokenType.RIGHT_BRACE,
    "and": TokenType.AND,
    "or": TokenType.OR,
    "not": TokenType.NOT
}

for match in re.finditer(r'"[^"]*"|#.*|\d+(?:\.\d+)?|[A-Za-z_]\w*|\*\*|==|!=|>=|<=|\+=|-=|\*=|/=|[(){};,]|[+\-*/%=<>]', code):
    element = match.group()
    position = match.start()
    line = code.count("\n", 0, position) + 1
    last_newline = code.rfind("\n", 0, position)
    column = position - last_newline

    if element.startswith("#") or element == "#":
        continue

    element_type = classify_string_or_number(element)

    if element_type == "int":
        element = int(element)
        token_type = TokenType.NUMBER
        keywordList.append(f"NUMBER({element})")
    elif element_type == "float":
        element = float(element)
        token_type = TokenType.NUMBER
        keywordList.append(f"NUMBER({element})")

    else:
        if element in grammar:
            token_type = grammar[element]
            keywordList.append(grammar[element])
        elif len(element) >= 2 and (element.startswith('"') and element.endswith('"')):
            token_type = TokenType.STRING
            element = element.strip('"')
            keywordList.append(f"STRING({element})")
        else:
            token_type = TokenType.IDENTIFIER
            keywordList.append(f"IDENTIFIER({element})")
    tokens.append(Token(token_type, element, line, column))

eof_line = code.count("\n") + 1
last_newline = code.rfind("\n")
eof_column = len(code) - last_newline

keywordList.append("EOF")
tokens.append(Token(TokenType.EOF, None, eof_line, eof_column))
print(tokens)