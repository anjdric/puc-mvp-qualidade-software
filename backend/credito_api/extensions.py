"""Extensões do Flask que eu crio sem aplicação e ligo depois, na factory.

Assim evito importação circular: os models importam `db` daqui, e a factory
chama `db.init_app(app)` quando a aplicação existe.
"""

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base declarativa do SQLAlchemy 2 para todas as entidades."""


db = SQLAlchemy(model_class=Base)
