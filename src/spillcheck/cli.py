import typer
from scanner import scanNclean, scanO
app = typer.Typer(name="spillcheck",help="sanitize your logs from passwords, api-keys, and secrets before sharing them")

@app.command()
def clean(log_path:str):
    pass