from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from api.models.base import Base


class Category(Base):
    __tablename__ = "categories"
    name: Mapped[str]
    expenses: Mapped[list["Expense"]] = relationship(back_populates="category")

    home_id: Mapped[int | None] = mapped_column(ForeignKey("homes.id"))
    home: Mapped["Home | None"] = relationship(back_populates="categories")

    __table_args__ = (
        UniqueConstraint(
            "name",
            "home_id",
            name="uq_categories_name_home_id",
        ),
    )
