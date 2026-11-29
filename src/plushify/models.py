from datetime import datetime

from flask_login import UserMixin
from sqlalchemy import ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db, login_manager


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(80))
    last_name: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    donations: Mapped[list[Plush]] = relationship(
        back_populates="donor",
        foreign_keys="Plush.donor_id",
        cascade="all, delete-orphan",
    )
    adoptions: Mapped[list[Plush]] = relationship(
        back_populates="adopter",
        foreign_keys="Plush.adopter_id",
    )

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


class Plush(db.Model):
    __tablename__ = "plushies"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[str] = mapped_column(Text)
    views: Mapped[int] = mapped_column(default=0, server_default="0")
    donor_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    adopter_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"), index=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    donor: Mapped[User] = relationship(
        back_populates="donations", foreign_keys=[donor_id])
    adopter: Mapped[User | None] = relationship(
        back_populates="adoptions", foreign_keys=[adopter_id]
    )

    @property
    def is_adopted(self) -> bool:
        return self.adopter_id is not None


@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    return db.session.get(User, int(user_id))
