from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, session
from flask_login import LoginManager, current_user
from flask_wtf.csrf import CSRFProtect

from config import Config
from database.models import Category, User, WishlistItem, db
from routes.admin import admin_bp
from routes.auth import auth_bp
from routes.cart import cart_bp
from routes.eco import eco_bp
from routes.main import main_bp
from utils.cart_service import get_cart_count

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"
csrf = CSRFProtect()


@login_manager.user_loader
def load_user(user_id: str):
    return db.session.get(User, int(user_id))


def create_app(config_class=Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure upload & image directories exist
    Path(app.config["PRODUCT_UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    Path(app.config["BANNER_UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(eco_bp)
    app.register_blueprint(admin_bp)

    @app.context_processor
    def inject_globals():
        try:
            nav_categories = Category.query.filter_by(is_active=True).order_by(Category.display_order.asc()).all()
            cart_count = get_cart_count()
            if current_user.is_authenticated:
                wish_rows = WishlistItem.query.filter_by(user_id=current_user.id).with_entities(WishlistItem.product_id).all()
                wishlist_ids = {r[0] for r in wish_rows}
            else:
                wishlist_ids = set()
        except Exception:
            nav_categories = []
            cart_count = 0
            wishlist_ids = set()

        compare_ids = list(session.get("compare_ids", []))
        return {
            "nav_categories": nav_categories,
            "cart_count": cart_count,
            "wishlist_count": len(wishlist_ids),
            "wishlist_product_ids": wishlist_ids,
            "compare_ids": compare_ids,
            "compare_count": len(compare_ids),
            "current_year": datetime.now().year,
        }

    @app.template_filter("inr")
    def format_inr(value) -> str:
        try:
            num = float(value or 0)
        except (TypeError, ValueError):
            num = 0.0
        if num.is_integer():
            return f"₹{int(num):,}"
        return f"₹{num:,.2f}"

    @app.errorhandler(403)
    def forbidden(_err):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(_err):
        return render_template("errors/404.html"), 404

    @app.cli.command("init-db")
    def init_db_command():
        from database.seed import seed_database

        db.create_all()
        seed_database(Path(app.static_folder))
        print("EcoCart database tables created and seeded.")

    return app


app = create_app()


if __name__ == "__main__":
    from database.seed import seed_database

    with app.app_context():
        db.create_all()
        seed_database(Path(app.static_folder))
    app.run(debug=True, host="127.0.0.1", port=5000)
