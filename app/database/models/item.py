
from typing import Optional, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from .inventory import Inventory


class Item(SQLModel, table=True):
    __tablename__ = "item"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    type: str

    inventories: list["Inventory"] = Relationship(
        back_populates="item"
    )
