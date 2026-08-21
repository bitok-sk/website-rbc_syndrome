import os
from website import create_app

app = create_app()

# -------------------------
# PRODUCTION UPLOAD CONFIG
# -------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR, "website", "static", "uploads")

app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50MB limit

app.config["ALLOWED_EXTENSIONS"] = {
    "png", "jpg", "jpeg",
    "mp4",
    "pdf", "docx", "xlsx"
}

# -------------------------
# RUN APP
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)