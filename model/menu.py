from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class Menu:
    id: str
    label: str
    fungsi: Callable[..., Any]
