import os

environment = os.getenv("DJANGO_ENV", "local")

if environment == "local":
    from .local import *
else:
    from .base import *
