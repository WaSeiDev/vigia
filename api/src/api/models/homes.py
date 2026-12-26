from sqlalchemy.orm import Mapped, relationship

from api.models.base import Base


class Home(Base):
    __tablename__ = "homes"
    name: Mapped[str]
    users: Mapped[list["User"]] = relationship(back_populates="home")
    categories: Mapped[list["Category"]] = relationship(back_populates="home")
