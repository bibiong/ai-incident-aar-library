"""AI Incident After-Action Library.

A structured library of after-action reviews of public AI safety incidents,
and the cross-incident analysis they support.
"""

__version__ = "1.0.0"

from .model import Incident, load_incidents, parse_incident  # noqa: F401
from .validate import validate_all, validate_incident  # noqa: F401

__all__ = [
    "Incident",
    "load_incidents",
    "parse_incident",
    "validate_all",
    "validate_incident",
    "__version__",
]
