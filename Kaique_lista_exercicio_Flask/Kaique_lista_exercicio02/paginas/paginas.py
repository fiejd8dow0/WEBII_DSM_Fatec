from flask import Blueprint, render_template

paginas_bp = Blueprint(
    "paginas",
    __name__,
    template_folder="../templates/paginas",
)


@paginas_bp.route("/")
def home():
    return render_template("index.html", title="Início")
