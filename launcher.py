from pathlib import Path
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
)
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from pathlib import Path
import random
import string
import re

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "app.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret-key-change-me"
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 465
app.config["MAIL_USE_SSL"] = True
app.config["MAIL_USERNAME"] = "your-email@gmail.com"
app.config["MAIL_PASSWORD"] = "your-email-password"

mail = Mail(app)

db = SQLAlchemy(app)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with app.app_context():
        db.create_all()


def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Нужно войти в систему, чтобы увидеть галерею.", "warning")
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)

    return wrapper


@app.route("/", methods=["GET"])
def index():
    if "user_id" in session:
        return redirect(url_for("gallery"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if not username or not password or not confirm_password:
            flash("Все поля обязательны для заполнения.", "danger")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Пароли не совпадают.", "danger")
            return redirect(url_for("register"))

        if len(password) < 6:
            flash("Пароль должен содержать минимум 6 символов.", "danger")
            return redirect(url_for("register"))

        if User.query.filter_by(username=username).first():
            flash("Имя пользователя уже занято.", "danger")
            return redirect(url_for("register"))

        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash("Регистрация успешна! Теперь вы можете войти.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Пожалуйста, введите имя пользователя и пароль.", "danger")
            return redirect(url_for("login"))

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            session["user_id"] = user.id
            session["username"] = user.username
            flash(f"Добро пожаловать, {user.username}!", "success")
            return redirect(url_for("gallery"))
        else:
            flash("Неверные учетные данные.", "danger")
            return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Вы вышли из системы.", "info")
    return redirect(url_for("login"))


CS2_SKINS = {
    "AK-47": [
        {"name": "AK-47 | Fire Serpent", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Fire%20Serpent%20(Field-Tested)"},
        {"name": "AK-47 | Neon Rider", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Neon%20Rider%20(Field-Tested)"},
        {"name": "AK-47 | Bloodsport", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Bloodsport%20(Field-Tested)"},
        {"name": "AK-47 | Legion of Anubis", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Legion%20of%20Anubis%20(Field-Tested)"},
        {"name": "AK-47 | Nightwish", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Nightwish%20(Field-Tested)"},
        {"name": "AK-47 | Vulcan", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Vulcan%20(Field-Tested)"},
        {"name": "AK-47 | Redline", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Redline%20(Field-Tested)"},
        {"name": "AK-47 | Asiimov", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Asiimov%20(Field-Tested)"},
        {"name": "AK-47 | Frontside Misty", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Frontside%20Misty%20(Field-Tested)"},
        {"name": "AK-47 | Ice Coaled", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Ice%20Coaled%20(Field-Tested)"},
        {"name": "AK-47 | Point Disarray", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Point%20Disarray%20(Field-Tested)"},
        {"name": "AK-47 | Rat Trap", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Rat%20Trap%20(Field-Tested)"},
        {"name": "AK-47 | Slate", "market_url": "https://steamcommunity.com/market/listings/730/AK-47%20%7C%20Slate%20(Field-Tested)"},
    ],
    "AWP": [
        {"name": "AWP | Dragon Lore", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Dragon%20Lore%20(Field-Tested)"},
        {"name": "AWP | Medusa", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Medusa%20(Field-Tested)"},
        {"name": "AWP | Hyper Beast", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Hyper%20Beast%20(Field-Tested)"},
        {"name": "AWP | Asiimov", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Asiimov%20(Field-Tested)"},
        {"name": "AWP | Oni Taiji", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Oni%20Taiji%20(Field-Tested)"},
        {"name": "AWP | Fade", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Fade%20(Field-Tested)"},
        {"name": "AWP | Lightning Strike", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Lightning%20Strike%20(Field-Tested)"},
        {"name": "AWP | Man-o'-war", "market_url": "https://steamcommunity.com/market/listings/730/AWP%20%7C%20Man-o%27-war%20(Field-Tested)"},
    ],
    "M4A4": [
        {"name": "M4A4 | Howl", "market_url": "https://steamcommunity.com/market/listings/730/M4A4%20%7C%20Howl%20(Field-Tested)"},
        {"name": "M4A4 | Neo-Noir", "market_url": "https://steamcommunity.com/market/listings/730/M4A4%20%7C%20Neo-Noir%20(Field-Tested)"},
        {"name": "M4A4 | Emperor", "market_url": "https://steamcommunity.com/market/listings/730/M4A4%20%7C%20Emperor%20(Field-Tested)"},
        {"name": "M4A4 | Desolate Space", "market_url": "https://steamcommunity.com/market/listings/730/M4A4%20%7C%20Desolate%20Space%20(Field-Tested)"},
        {"name": "M4A4 | Buzz Kill", "market_url": "https://steamcommunity.com/market/listings/730/M4A4%20%7C%20Buzz%20Kill%20(Field-Tested)"},
        {"name": "M4A4 | The Emperor", "market_url": "https://steamcommunity.com/market/listings/730/M4A4%20%7C%20The%20Emperor%20(Field-Tested)"},
    ],
    "M4A1-S": [
        {"name": "M4A1-S | Hyper Beast", "market_url": "https://steamcommunity.com/market/listings/730/M4A1-S%20%7C%20Hyper%20Beast%20(Field-Tested)"},
        {"name": "M4A1-S | Mecha Industries", "market_url": "https://steamcommunity.com/market/listings/730/M4A1-S%20%7C%20Mecha%20Industries%20(Field-Tested)"},
        {"name": "M4A1-S | Golden Coil", "market_url": "https://steamcommunity.com/market/listings/730/M4A1-S%20%7C%20Golden%20Coil%20(Field-Tested)"},
        {"name": "M4A1-S | Nightmare", "market_url": "https://steamcommunity.com/market/listings/730/M4A1-S%20%7C%20Nightmare%20(Field-Tested)"},
        {"name": "M4A1-S | Decimator", "market_url": "https://steamcommunity.com/market/listings/730/M4A1-S%20%7C%20Decimator%20(Field-Tested)"},
    ],
    "Glock-18": [
        {"name": "Glock-18 | Fade", "market_url": "https://steamcommunity.com/market/listings/730/Glock-18%20%7C%20Fade%20(Field-Tested)"},
        {"name": "Glock-18 | Water Elemental", "market_url": "https://steamcommunity.com/market/listings/730/Glock-18%20%7C%20Water%20Elemental%20(Field-Tested)"},
        {"name": "Glock-18 | Neo-Noir", "market_url": "https://steamcommunity.com/market/listings/730/Glock-18%20%7C%20Neo-Noir%20(Field-Tested)"},
        {"name": "Glock-18 | Oxide Blaze", "market_url": "https://steamcommunity.com/market/listings/730/Glock-18%20%7C%20Oxide%20Blaze%20(Field-Tested)"},
    ],
    "USP-S": [
        {"name": "USP-S | Kill Confirmed", "market_url": "https://steamcommunity.com/market/listings/730/USP-S%20%7C%20Kill%20Confirmed%20(Field-Tested)"},
        {"name": "USP-S | Neo-Noir", "market_url": "https://steamcommunity.com/market/listings/730/USP-S%20%7C%20Neo-Noir%20(Field-Tested)"},
        {"name": "USP-S | Orion", "market_url": "https://steamcommunity.com/market/listings/730/USP-S%20%7C%20Orion%20(Field-Tested)"},
        {"name": "USP-S | Cyrex", "market_url": "https://steamcommunity.com/market/listings/730/USP-S%20%7C%20Cyrex%20(Field-Tested)"},
        {"name": "USP-S | Flashback", "market_url": "https://steamcommunity.com/market/listings/730/USP-S%20%7C%20Flashback%20(Field-Tested)"},
    ],
    "Desert Eagle": [
        {"name": "Desert Eagle | Blaze", "market_url": "https://steamcommunity.com/market/listings/730/Desert%20Eagle%20%7C%20Blaze%20(Field-Tested)"},
        {"name": "Desert Eagle | Code Red", "market_url": "https://steamcommunity.com/market/listings/730/Desert%20Eagle%20%7C%20Code%20Red%20(Field-Tested)"},
        {"name": "Desert Eagle | Hypnotic", "market_url": "https://steamcommunity.com/market/listings/730/Desert%20Eagle%20%7C%20Hypnotic%20(Field-Tested)"},
        {"name": "Desert Eagle | Kumicho Dragon", "market_url": "https://steamcommunity.com/market/listings/730/Desert%20Eagle%20%7C%20Kumicho%20Dragon%20(Field-Tested)"},
        {"name": "Desert Eagle | Pilot", "market_url": "https://steamcommunity.com/market/listings/730/Desert%20Eagle%20%7C%20Pilot%20(Field-Tested)"},
    ],
    "Knife": [
        {"name": "Karambit | Fade", "market_url": "https://steamcommunity.com/market/listings/730/Karambit%20%7C%20Fade%20(Field-Tested)"},
        {"name": "Karambit | Doppler", "market_url": "https://steamcommunity.com/market/listings/730/Karambit%20%7C%20Doppler%20(Field-Tested)"},
        {"name": "Butterfly Knife | Fade", "market_url": "https://steamcommunity.com/market/listings/730/Butterfly%20Knife%20%7C%20Fade%20(Field-Tested)"},
        {"name": "Butterfly Knife | Doppler", "market_url": "https://steamcommunity.com/market/listings/730/Butterfly%20Knife%20%7C%20Doppler%20(Field-Tested)"},
        {"name": "M9 Bayonet | Fade", "market_url": "https://steamcommunity.com/market/listings/730/M9%20Bayonet%20%7C%20Fade%20(Field-Tested)"},
        {"name": "M9 Bayonet | Doppler", "market_url": "https://steamcommunity.com/market/listings/730/M9%20Bayonet%20%7C%20Doppler%20(Field-Tested)"},
        {"name": "Bayonet | Fade", "market_url": "https://steamcommunity.com/market/listings/730/Bayonet%20%7C%20Fade%20(Field-Tested)"},
        {"name": "Bayonet | Doppler", "market_url": "https://steamcommunity.com/market/listings/730/Bayonet%20%7C%20Doppler%20(Field-Tested)"},
    ],
}


@app.route("/gallery")
@login_required
def gallery():
    username = session.get("username")
    return render_template("gallery.html", skins=CS2_SKINS, username=username)


if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="0.0.0.0", port=5000)
