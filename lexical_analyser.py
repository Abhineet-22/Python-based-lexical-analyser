import re

keywords  = ["if", "else", "elif", "while", "for", "return", "def", "class",
    "import", "from", "as", "in", "not", "and", "or", "is", "lambda",
    "pass", "break", "continue", "try", "except", "finally", "raise",
    "with", "yield", "del", "global", "nonlocal", "assert",]

literals = ["True", "False", "None"]

token_category = [
    ("STRING",      r'"""[\s\S]*?"""|'                    
                    r"'''[\s\S]*?'''|"                    
                    r'"(?:\\.|[^"\\])*"|'                 
                    r"'(?:\\.|[^'\\])*'"),                

    ("FLOAT",       r"\d+\.\d*([eE][+-]?\d+)?|"
                    r"\d*\.\d+([eE][+-]?\d+)?|"
                    r"\d+[eE][+-]?\d+"),                  
    
    ("INTEGER",     r"0[xX][0-9a-fA-F]+|"                
                    r"0[oO][0-7]+|"                       
                    r"0[bB][01]+|"                        
                    r"\d+"),                             
    
    ("IDENTIFIER",  r"[A-Za-z_]\w*"),                    
    
    ("OPERATOR",    r"//=|>>=|<<=|\*\*=|"                
                    r"==|!=|<=|>=|//|\*\*|->|:=|"        
                    r"[+\-*%&|^~<>=!]"),               
    
    ("DELIMITER",   r"[(){}\[\],;:.]"),                  
    
    ("NEWLINE",     r"\n"),                              
    
    ("WHITESPACE",  r"[ \t\r]+"),                        
    
    ("MISMATCH",    r"."),                               
]

inp = input("Enter your code: ")

def tokenize(code):
    token_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_category)
    for match in re.finditer(token_regex, code):
        kind = match.lastgroup
        value = match.group()
        if kind == "IDENTIFIER" and value in keywords:
            kind = "KEYWORD"
        elif kind == "IDENTIFIER" and value in literals:
            kind = "LITERAL"
        elif kind == "WHITESPACE":
            continue
        elif kind == "MISMATCH":
            raise RuntimeError(f"Unexpected character: {value}")
        yield (kind, value)

for kind, value in tokenize(inp):
    print(f"{kind}: {value}")