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
    EOF = auto()

@dataclass
class Token:
    type: TokenType
    value: object
    line: int
    column: int

with open("examples/tokentest.mini", "r") as f:
    code = f.read()

codeElements = []
keywordList = []

codeElements = re.findall(r'"[^"]*"|#.*|\d+(?:\.\d+)?|[A-Za-z_]\w*|\*\*|==|!=|>=|<=|\+=|-=|\*=|/=|[(){};,]|[+\-*/%=<>]', code)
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

for element in codeElements:
    
    if element.startswith("#") or element == "#":
        continue

    element_type = classify_string_or_number(element)

    if element_type == "int":
        element = int(element)
        keywordList.append(f"NUMBER({element})")
    elif element_type == "float":
        element = float(element)
        keywordList.append(f"NUMBER({element})")

    else:
        if element in grammar:
            keywordList.append(grammar[element])
        elif len(element) >= 2 and (element.startswith('"') and element.endswith('"')) or (element.startswith("'") and element.endswith("'")):
            keywordList.append(f"STRING({element})")
        else:
            keywordList.append(f"IDENTIFIER({element})")
keywordList.append("EOF")
print(keywordList)
