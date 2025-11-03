# __init__.py executes when the package (this folder) is imported for the
# first time. It is good practice to not include logic in __init__.py, but
# list artifacts exposed from the package. In that sence, 'imports' can be
# viewed as 'exports' of this package.
"""Public API for the src.expressions package.

Prefer the exercise implementation in `expressions.py`. If that is not
present, fall back to the solution implementation in `expressions_impl`.
"""

try:
    from .expressions import Expressions
except Exception:
    # fallback: expressions_impl exports Expressions_sol
    from .expressions_impl import Expressions_sol as Expressions

from .main import main
