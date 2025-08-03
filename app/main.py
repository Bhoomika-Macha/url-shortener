from flask import Flask, request, jsonify, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import string, random, re

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///urls.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Health Check Endpoints ---
@app.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

# --- Model ---
class ShortURL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(2048), nullable=False)
    short_code = db.Column(db.String(6), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    click_count = db.Column(db.Integer, default=0)

with app.app_context():
    db.create_all()

# --- Utils ---
def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def is_valid_url(url):
    return re.match(r'https?://\S+\.\S+', url)

# --- POST /api/shorten ---
@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get("url")

    if not original_url or not is_valid_url(original_url):
        return jsonify({"error": "Invalid or missing URL"}), 400

    # Check if URL already exists
    existing = ShortURL.query.filter_by(original_url=original_url).first()
    if existing:
        return jsonify({
            "short_code": existing.short_code,
            "short_url": f"http://localhost:5000/{existing.short_code}"
        }), 200

    short_code = generate_short_code()
    while ShortURL.query.filter_by(short_code=short_code).first():
        short_code = generate_short_code()

    new_url = ShortURL(original_url=original_url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

# --- GET /<short_code> ---
@app.route('/<string:short_code>', methods=['GET'])
def redirect_to_original(short_code):
    entry = ShortURL.query.filter_by(short_code=short_code).first()

    if not entry:
        return jsonify({"error": "Short code not found"}), 404

    entry.click_count += 1
    db.session.commit()

    return redirect(entry.original_url)

# --- GET /api/stats/<short_code> ---
@app.route('/api/stats/<string:short_code>', methods=['GET'])
def get_stats(short_code):
    entry = ShortURL.query.filter_by(short_code=short_code).first()

    if not entry:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify({
        "url": entry.original_url,
        "clicks": entry.click_count,
        "created_at": entry.created_at.strftime("%Y-%m-%d %H:%M:%S")
    }), 200

# --- Run App ---
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
