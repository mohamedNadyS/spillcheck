from patterns import PATTERNS, Pattern
from re import search
def scanNclean(text:str,patterns:list[Pattern]=PATTERNS,scan:bool=True):
    found_patterns = {}
    if scan:
        for i in patterns:
            if search(i.pattern,text):
                found_patterns[i.type]=found_patterns.get(i.type, 0)+1
                text = i.pattern.sub(i.replacement,text)
    else:
        for i in patterns:
            text = i.pattern.sub(i.replacement,text)
    return text, found_patterns

#def scanO(text:str, patterns:list[Pattern]=PATTERNS):
#    for i in patterns:
#        if search(i.pattern,text):
#            found_patterns[i.type]=found_patterns.get(i.type,0)+1