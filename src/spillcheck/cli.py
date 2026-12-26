import typer
from scanner import scanNclean, extract, logfile
app = typer.Typer(name="spillcheck",help="sanitize your logs from passwords, api-keys, and secrets before sharing them")

@app.command()
def clean(log_path:str,scan:bool=True,output_name:str|None=None,ouput_extension:str|None=None):
    txt = extract(log_path)
    text, found_patterns =scanNclean(txt,scan=scan)
    fullpath=logfile(text,log_path,output_name,ouput_extension)
    return f"your sensetived file is saved at {fullpath}]\n\n", found_patterns
    