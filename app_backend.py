import os
from flask import Flask, send_file, abort
from flask_cors import CORS
from werkzeug.utils import safe_join

app = Flask(__name__)

# Configuration CORS sécurisée - limiter aux domaines autorisés
allowed_origins = os.environ.get("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
CORS(app, origins=allowed_origins)

@app.route("/api/crystal/audio")
def crystal_audio():
    # Construction sécurisée du chemin du fichier
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filename = "crystal_intro.mp3"
    file_path = safe_join(base_dir, "static/audio", filename)
    
    # Vérification que le fichier existe et est dans le répertoire autorisé
    if not file_path or not os.path.isfile(file_path):
        abort(404, description="Fichier audio non trouvé")
    
    return send_file(file_path, mimetype="audio/mpeg")

@app.errorhandler(404)
def not_found(error):
    return {"error": "Ressource non trouvée"}, 404

@app.errorhandler(500)
def internal_error(error):
    return {"error": "Erreur interne du serveur"}, 500

if __name__ == "__main__":
    # Debug désactivé par défaut pour la production
    debug_mode = os.environ.get("FLASK_DEBUG", "False").lower() in ("true", "1", "yes")
    port = int(os.environ.get("PORT", 9091))
    # En production, utiliser un serveur WSGI comme Gunicorn au lieu de app.run()
    # host=\"0.0.0.0\" est nécessaire pour le développement Docker/container
    app.run(debug=debug_mode, port=port, host="0.0.0.0")  # nosec B104
