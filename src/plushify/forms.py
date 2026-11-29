from flask_wtf import FlaskForm
from sqlalchemy import func, select
from wtforms import EmailField, PasswordField, StringField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError

from .extensions import db
from .models import Plush, User


def _strip(value: str | None) -> str | None:
    return value.strip() if isinstance(value, str) else value


def _normalize_email(value: str | None) -> str | None:
    return value.strip().lower() if isinstance(value, str) else value


class RegisterForm(FlaskForm):
    first_name = StringField(
        "Nombre",
        filters=[_strip],
        validators=[
            DataRequired("Nombre no puede estar vacío"),
            Length(min=2, max=80,
                   message="Nombre debe tener entre 2 y 80 caracteres"),
        ],
    )
    last_name = StringField(
        "Apellido",
        filters=[_strip],
        validators=[
            DataRequired("Apellido no puede estar vacío"),
            Length(min=2, max=80,
                   message="Apellido debe tener entre 2 y 80 caracteres"),
        ],
    )
    email = EmailField(
        "E-mail",
        filters=[_normalize_email],
        validators=[
            DataRequired("E-mail no puede estar vacío"),
            Email("E-mail no tiene un formato válido",
                  check_deliverability=False),
            Length(max=255),
        ],
    )
    password = PasswordField(
        "Contraseña",
        validators=[
            DataRequired("Contraseña no puede estar vacía"),
            Length(min=8, message="Contraseña debe tener al menos 8 caracteres"),
        ],
    )
    confirm_password = PasswordField(
        "Conf. Contraseña",
        validators=[
            DataRequired("Confirmación no puede estar vacía"),
            EqualTo("password", "Contraseña y Confirmación deben ser iguales"),
        ],
    )

    def validate_email(self, field: EmailField) -> None:
        exists = db.session.scalar(
            select(User.id).where(User.email == field.data))
        if exists:
            raise ValidationError("El e-mail ya está registrado")


class LoginForm(FlaskForm):
    email = EmailField(
        "E-mail",
        filters=[_normalize_email],
        validators=[
            DataRequired("E-mail no puede estar vacío"),
            Email("E-mail no tiene un formato válido",
                  check_deliverability=False),
        ],
    )
    password = PasswordField(
        "Contraseña",
        validators=[DataRequired("Contraseña no puede estar vacía")],
    )

    user: User | None = None

    def validate(self, extra_validators=None) -> bool:
        if not super().validate(extra_validators):
            return False
        user = db.session.scalar(
            select(User).where(User.email == self.email.data))
        if user is None:
            self.email.errors.append("El e-mail no está registrado")
            return False
        if not user.check_password(self.password.data):
            self.password.errors.append("La contraseña es incorrecta")
            return False
        self.user = user
        return True


class PlushForm(FlaskForm):
    name = StringField(
        "Nombre",
        filters=[_strip],
        validators=[
            DataRequired("Nombre no puede estar vacío"),
            Length(max=100, message="Nombre no puede superar 100 caracteres"),
        ],
    )
    description = TextAreaField(
        "Descripción",
        filters=[_strip],
        validators=[DataRequired("Descripción no puede estar vacía")],
    )

    def __init__(self, *args, plush_id: int | None = None, **kwargs):
        super().__init__(*args, **kwargs)
        self.plush_id = plush_id

    def validate_name(self, field: StringField) -> None:
        query = select(Plush.id).where(
            func.lower(Plush.name) == field.data.lower())
        if self.plush_id is not None:
            query = query.where(Plush.id != self.plush_id)
        if db.session.scalar(query):
            raise ValidationError("Ya existe un peluche con ese nombre")
