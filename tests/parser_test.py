from src.minilang import lexer, parser

test = parser.Parser([lexer.Token(lexer.TokenType.NUMBER, 6767, 1, 1),lexer.Token(lexer.TokenType.STRING, "DING DONGG", 1, 1),lexer.Token(lexer.TokenType.EOF, None, 1, 1)])
for _ in range(2):
    print(test.parse_expression())