from src.minilang import lexer, parser

test = parser.Parser(lexer.Token(lexer.TokenType.NUMBER, 67, 1, 1))
print(test.parse_expression())