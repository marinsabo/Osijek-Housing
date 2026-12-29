from decimal import Decimal
from sqlalchemy import CheckConstraint, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from app.core.models import Base

class SavedSearch(Base):
    __tablename__ = "saved_search"
    __table_args__ = (CheckConstraint("rooms > 0", name="rooms"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    min_price: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    max_price: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    rooms: Mapped[int | None] = mapped_column()