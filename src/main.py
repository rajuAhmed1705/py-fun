try:
    from .calculator import main as main_calculator
except ImportError:
    # calculator package is optional for this run; allow expressions to run
    main_calculator = None
from .expressions import main as main_expressions

def main():
    # main_calculator()
    main_expressions()
