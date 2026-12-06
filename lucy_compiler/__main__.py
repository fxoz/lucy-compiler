import sys

from . import runtime
from . import compiler

from rich import print

print("`[bold green]Lucy Compiler[/]")

print(sys.argv[0])

runtime.run(compiler.compile(file_path=sys.argv[1]), silent=False, debug=True)
