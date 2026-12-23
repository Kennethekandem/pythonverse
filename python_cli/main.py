import typer
from rich import print
from rich.console import Console
from rich.table import Table
from typing import Optional

app = typer.Typer()
console = Console()
err_console = Console(stderr=True)

data = {
  "name": "random spawn",
  "age": 23,
  "items": [{"name": "Portal gun"}, {"name": "Plombus"}],
  "active": True,
  "affiliation": None,
}

@app.command()
def hello(name:str):
  print(f"hello {name}")
  print("here is the data")
  print(data)
  print("[bold red]Alert![/bold red] [green]Portal gun [/green] shooting! :boom:")

@app.command()
def goodbye(name:str, formal: bool = False):
	if formal:
		print(f" Goodbye Ms. {name}. Have a good day")
	if name == 'error':
		err_console.print("there is an written log to standard error")
	else:
		print(f"Bye {name}")
		
@app.command()
def table():
	table = Table("name", "Item")
	table.add_row("Rick", "Portal gun")
	table.add_row("Tom", "Chisel")
	console.print(table)

# def type_example(name: str, formal: bool = False, intro: Optional[str] = None):
  #  pass

# def main(name:str):
#	print(f"hello {name}")

if __name__ == "__main__":
	app()

