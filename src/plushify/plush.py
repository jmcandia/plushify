from flask import Blueprint, abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from .extensions import db
from .forms import PlushForm
from .models import Plush

bp = Blueprint("plush", __name__)


def _get_plush(plush_id: int) -> Plush:
    plush = db.session.get(Plush, plush_id)
    if plush is None:
        abort(404)
    return plush


def _get_own_plush(plush_id: int) -> Plush:
    plush = _get_plush(plush_id)
    if plush.donor_id != current_user.id:
        abort(403)
    return plush


@bp.get("/dashboard")
@login_required
def dashboard():
    plushies = db.session.scalars(
        select(Plush)
        .options(selectinload(Plush.donor))
        .order_by(Plush.created_at.desc(), Plush.id.desc())
    ).all()
    return render_template("plush/dashboard.html", plushies=plushies)


@bp.route("/add", methods=["GET", "POST"])
@login_required
def create():
    form = PlushForm()
    if form.validate_on_submit():
        plush = Plush(
            name=form.name.data,
            description=form.description.data,
            donor_id=current_user.id,
        )
        db.session.add(plush)
        db.session.commit()
        flash(f"«{plush.name}» fue donado. ¡Gracias!", "success")
        return redirect(url_for("plush.dashboard"))
    status = 422 if form.is_submitted() else 200
    return render_template("plush/form.html", form=form, title="Nueva Donación"), status


@bp.route("/edit/<int:plush_id>", methods=["GET", "POST"])
@login_required
def edit(plush_id: int):
    plush = _get_own_plush(plush_id)
    form = PlushForm(obj=plush, plush_id=plush.id)
    if form.validate_on_submit():
        plush.name = form.name.data
        plush.description = form.description.data
        db.session.commit()
        flash(f"«{plush.name}» fue actualizado.", "success")
        return redirect(url_for("plush.dashboard"))
    status = 422 if form.is_submitted() else 200
    return render_template(
        "plush/form.html", form=form, title="Editar Donación", plush=plush
    ), status


@bp.post("/delete/<int:plush_id>")
@login_required
def delete(plush_id: int):
    plush = _get_own_plush(plush_id)
    db.session.delete(plush)
    db.session.commit()
    flash(f"«{plush.name}» fue borrado.", "success")
    return redirect(url_for("plush.dashboard"))


@bp.post("/adopt/<int:plush_id>")
@login_required
def adopt(plush_id: int):
    plush = _get_plush(plush_id)
    if plush.donor_id == current_user.id:
        flash("No puedes adoptar un peluche que tú donaste.", "error")
    elif plush.is_adopted:
        flash(f"«{plush.name}» ya fue adoptado.", "error")
    else:
        plush.adopter_id = current_user.id
        db.session.commit()
        flash(f"¡Adoptaste a «{plush.name}»!", "success")
    return redirect(url_for("plush.dashboard"))


@bp.get("/show/<int:plush_id>")
@login_required
def detail(plush_id: int):
    plush = _get_plush(plush_id)
    # Incremento atómico en SQL: evita perder visitas con requests concurrentes.
    plush.views = Plush.views + 1
    db.session.commit()
    return render_template("plush/detail.html", plush=plush)
