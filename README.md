# CoreRouter

Backend Flask sécurisé pour la gestion de flux audio.

## Fonctionnalités

- API REST pour servir des fichiers audio
- Configuration CORS sécurisée avec origines personnalisables
- Gestion des erreurs HTTP appropriée
- Support de déploiement continu via GitHub Actions

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Variables d'environnement disponibles :

- `ALLOWED_ORIGINS` : Liste des origines autorisées pour CORS (séparées par des virgules). Par défaut : `http://localhost:3000`
- `FLASK_DEBUG` : Active le mode debug (`True`/`False`). Par défaut : `False`
- `PORT` : Port d'écoute du serveur. Par défaut : `9091`

## Démarrage

### Développement

```bash
export FLASK_DEBUG=True
python app_backend.py
```

### Production

Utilisez Gunicorn pour la production :

```bash
gunicorn -w 4 -b 0.0.0.0:9091 app_backend:app
```

## Sécurité

Ce projet inclut plusieurs mesures de sécurité :

- **CORS restreint** : Seules les origines autorisées peuvent accéder à l'API
- **Validation des chemins** : Utilisation de `safe_join` pour prévenir les attaques par traversée de répertoire
- **Debug désactivé** : Le mode debug est désactivé par défaut en production
- **Gestion des erreurs** : Les erreurs retournent des réponses JSON appropriées sans divulguer d'informations sensibles
- **Secrets externalisés** : Les informations sensibles (hôtes, identifiants) sont stockées dans les secrets GitHub

## Structure du projet

```
/workspace
├── app_backend.py          # Application Flask principale
├── requirements.txt        # Dépendances Python
├── README.md              # Ce fichier
├── static/
│   └── audio/             # Fichiers audio servis par l'API
└── .github/
    └── workflows/
        └── deploy.yml     # Pipeline CI/CD
```

## Endpoints API

### GET /api/crystal/audio

Retourne le fichier audio `crystal_intro.mp3`.

**Réponse :**
- Content-Type: `audio/mpeg`
- Status: `200 OK` ou `404 Not Found`

## Déploiement

Le déploiement automatique est configuré via GitHub Actions. Lors d'un push sur la branche `main` :

1. Le code est checkouté
2. Les dépendances sont installées
3. Des vérifications de sécurité sont exécutées (bandit)
4. Le code est déployé sur le VPS via SSH

**Prérequis :** Configurez les secrets GitHub suivants :
- `VPS_HOST` : Adresse IP ou hostname du VPS
- `VPS_USERNAME` : Nom d'utilisateur SSH
- `SSH_PRIVATE_KEY` : Clé privée SSH pour l'authentification
