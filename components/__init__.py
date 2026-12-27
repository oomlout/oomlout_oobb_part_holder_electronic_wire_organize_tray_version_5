"""Local components take precedence over globally installed OOBB modules."""
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
