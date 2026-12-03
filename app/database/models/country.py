from typing import Optional, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from .user import User
    from .city import City


class Country(SQLModel, table=True):
    __tablename__ = "country"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", ondelete="CASCADE")
    name: str

    owner: Optional["User"] = Relationship(
        back_populates="countries"
    )

    cities: list["City"] = Relationship(
        back_populates="country"
    )