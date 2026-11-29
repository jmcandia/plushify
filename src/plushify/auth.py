from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required, login_user, logout_user

from .extensions import db
from .forms import LoginForm, RegisterForm
from .models import User

bp = Blueprint("auth", __name__)


def _render_index(register_form=None, login_form=None, status: int = 200):
    return (
        render_template(
            "auth/index.html",
            register_form=register_form or RegisterForm(prefix="register"),
            login_form=login_form or LoginForm(prefix="login"),
        ),
        status,
    )


@bp.get("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("plush.dashboard"))
    return _render_index()


@bp.post("/register")
def register():
    form = RegisterForm(prefix="register")
    if not form.validate_on_submit():
        return _render_index(register_form=form, status=422)

    user = User(
        first_name=form.first_name.data,
        last_name=form.last_name.data,
        email=form.email.data,
    )
    user.set_password(form.password.data)
    db.session.add(user)
    db.session.commit()

    login_user(user)
    flash(f"¡Cuenta creada! Bienvenido, {user.first_name}.", "success")
    return redirect(url_for("plush.dashboard"))


@bp.post("/login")
def login():
    form = LoginForm(prefix="login")
    if not form.validate_on_submit():
        return _render_index(login_form=form, status=422)

    login_user(form.user)
    return redirect(url_for("plush.dashboard"))


@bp.post("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada.", "success")
    return redirect(url_for("auth.index"))
