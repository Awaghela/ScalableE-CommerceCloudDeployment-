import os
from app import create_app, db

app = create_app()

# Create tables on startup (simple demo behavior)
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
