import typer
from src.spillcheck.scanner import scanNclean, extract, logfile, scanO, log_scan
app = typer.Typer(name="spillcheck",help="sanitize your logs from passwords, api-keys, and secrets before sharing them")

@app.command()
def clean(log_path:str,
    scan:bool=typer.Option(True,"--no-scan","-s",help="scan and save scanning resulting not just cleaning the file"),
    output_name:str|None=typer.Option(None,"--output-name","-n",help="custom name for the cleaned output file"),
    ouput_extension:str|None=typer.Option(None,"--output-ext","-e",help="custom file extension for the cleaned output file (.log, .txt)")):

    txt = extract(log_path)
    text, found_patterns =scanNclean(txt,scan=scan)
    fullpath=logfile(text,log_path,output_name,ouput_extension)
    typer.secho(f"your sanitized file is save at '{fullpath}'\n",fg=typer.colors.GREEN,bold=True)
    if scan:
        typer.secho("----------------\nfound patterns:\n",fg=typer.colors.CYAN,bold=True)
        typer.secho(f"pattern type   :  count")
        for i,c in found_patterns.items():
            typer.secho(f"{i}   :   {c}")

@app.command()
def scan(log_path:str,save:bool=typer.Option(False,"--save","-s",help="save the scanning results (saved at the log file path with the name [orginal_name.scan.json])")):
    txt = extract(log_path)
    found_patterns = scanO(txt)
    if save:
        fullpath=log_scan(found_patterns,log_path)
        typer.secho(f"the recognized patterns saved at '{fullpath}'")

    typer.secho("----------------\nfound patterns:\n",fg=typer.colors.CYAN,bold=True)
    typer.secho(f"pattern type   :  count")
    for i,c in found_patterns.items():
        typer.secho(f"{i}   :   {c}")
