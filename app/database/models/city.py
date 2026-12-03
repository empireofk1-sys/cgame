
from typing import Optional, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from .country import Country
    from .inventory import Inventory


class City(SQLModel, table=True):
    __tablename__ = "city"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: Optional[str] = None

    country_id: int = Field(
        foreign_key="country.id",
        ondelete="CASCADE"
    )

    card_count: int = Field(default=0)
    building_count: int = Field(default=0)

    up_neighbor: Optional[int] = Field(
        default=None,
        foreign_key="city.id"
    )
    down_neighbor: Optional[int] = Field(
        default=None,
        foreign_key="city.id"
    )
    left_neighbor: Optional[int] = Field(
        default=None,
        foreign_key="city.id"
    )
    right_neighbor: Optional[int] = Field(
        default=None,
        foreign_key="city.id"
    )

    country: Optional["Country"] = Relationship(
        back_populates="cities"
    )

    inventory: list["Inventory"] = Relationship(
        back_populates="city"
    )
