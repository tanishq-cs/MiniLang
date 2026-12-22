from .lexer import TokenType, Token
from . import nodes

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    @property
    def current_token(self):
        return self.tokens[self.position]

    def advance(self):
        if self.current_token.type != TokenType.EOF:
            self.position += 1

    def expect(self, expected_token):
        if self.current_token.type != expected_token:
            raise SyntaxError # (Hold off for now, maybe once we're done with the project) Instead of raising a python error, we could create error types like we created token types and raise Syntax Error that way instead (maybe we could customise our errors and make them sound fun too), and then it would flag it and wouldnt let it proceed further
        else:
            token = self.current_token
            self.advance()
            return token

    def parse_expression(self):
        if self.current_token.type == TokenType.NUMBER:
            node = nodes.NumberNode(self.current_token.value)
            self.advance()
            return node
        elif self.current_token.type == TokenType.STRING:
            node = nodes.StringNode(self.current_token.value)
            self.advance()
            return node
            
        else:
            raise SyntaxError