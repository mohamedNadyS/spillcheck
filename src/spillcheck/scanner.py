from spillcheck.patterns import PATTERNS, Pattern
from pathlib import Path
from re import finditer
import json
class SameFileError(FileExistsError):
    """raised when output path resolves to the original input file"""
def extract(log_path:str):
    with open(log_path,"r",encoding="utf-8") as file:
        text=file.read()
    return text

def scanNclean(text:str,patterns:list[Pattern]=PATTERNS,report:bool=True)->tuple[str,dict[str,int]]:
    found_patterns = {}
    for i in patterns:
        if report:
            text,count = i.pattern.subn(i.replacement,text)
            if count > 0:        
                found_patterns[i.type]=found_patterns.get(i.type, 0)+count
        else:
            text = i.pattern.sub(i.replacement,text)
    return text, found_patterns

def logfile(text:str,save_path:str,file_name:str|None,file_extension:str|None,overwrite:bool,inplace:bool):
    ogpath=Path(save_path)
    if inplace:
        fullpath = ogpath
    elif file_name and file_extension:
        fullpath = ogpath.with_name(f"{file_name}.{file_extension.lstrip('.')}")
    elif file_name:
        fullpath = ogpath.with_stem(file_name)
    elif file_extension:
        fullpath = ogpath.with_suffix(f".{file_extension.lstrip('.')}")
    else:
        fullpath = ogpath.with_name(f"{ogpath.stem}_sanitized{ogpath.suffix}")

    if not inplace and fullpath.resolve()==ogpath.resolve():
        raise SameFileError(f"output path matches input file: {ogpath}")

    fullpath.parent.mkdir(parents=True,exist_ok=True)
    wx = "w" if (overwrite and not fullpath.resolve()==ogpath.resolve()) or inplace else "x"
    with open(fullpath,wx,encoding="utf-8") as file:
        file.write(text)

    return fullpath


def scanO(text:str, patterns:list[Pattern]=PATTERNS):
    found_patterns = {}
    for i in patterns:
        c = sum(1 for _ in finditer(i.pattern,text))
        if c:
            found_patterns[i.type]=found_patterns.get(i.type,0)+c
    return found_patterns

def log_scan(found_patterns:dict,save_path:str,overwrite:bool):
    ogpath=Path(save_path)
    fullpath = ogpath.with_name(f"{ogpath.stem}.scan.json")
    wx = "w" if overwrite else "x"
    with open(fullpath, wx,encoding="utf-8") as file:
        json.dump(found_patterns,file,indent=4)
    return fullpath
