from dataclasses import dataclass
from lexer import TokenType

@dataclass
class ASTNode:
    pass

@dataclass
class StringNode(ASTNode):
    value: str

@dataclass
class BooleanNode(ASTNode):
    value: bool

@dataclass
class NumberNode(ASTNode):
    value: int | float

@dataclass
class BinaryOperationNode(ASTNode):
    left: ASTNode
    right: ASTNode
    operator: TokenType

@dataclass
class VariableDeclarationNode(ASTNode):
    name: str
    value: ASTNode

print(NumberNode(95))
print(StringNode("MiniLang"))
print(BooleanNode(True))
