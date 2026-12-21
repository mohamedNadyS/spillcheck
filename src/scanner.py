from patterns import PATTERNS, Pattern
from re import search
def scan(text:str,patterns:list[Pattern]=PATTERNS):
    for i in patterns:
        text = i.pattern.sub(i.replacement,text)
    return text
