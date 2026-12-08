
from typing import Optional, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from .item import Item
    from .city import City


class Inventory(SQLModel, table=True):
    __tablename__ = "inventory"

    id: Optional[int] = Field(default=None, primary_key=True)

    item_id: int = Field(
        foreign_key="item.id",
        ondelete="CASCADE"
    )

    city_id: int = Field(
        foreign_key="city.id",
        ondelete="CASCADE"
    )

    quantity: int = Field(default=0)

    item: Optional["Item"] = Relationship(
        back_populates="inventories"
    )

    city: Optional["City"] = Relationship(
        back_populates="inventory"
    )
