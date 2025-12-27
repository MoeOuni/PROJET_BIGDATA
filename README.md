# Projet Big Data

Un pipeline de streaming de données utilisant Kafka, Logstash et Python.

## Prérequis

- Python 3.x
- Docker et Docker Compose

## Installation

1. **Créer et activer l'environnement virtuel :**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Installer les dépendances Python :**
   ```bash
   pip install kafka-python pandas
   ```

3. **Démarrer les services avec Docker Compose :**
   ```bash
   docker-compose up -d
   ```

## Utilisation

Exécuter le producteur pour diffuser les données :
```bash
python producer.py
```

## Structure du Projet

- `producer.py` - Producteur Kafka pour le streaming de données
- `data.csv` - Fichier de données source
- `logstash.conf` - Configuration de Logstash
- `docker-compose.yml` - Configuration des services Docker

## Désactiver l'Environnement

```bash
deactivate
```
