# Random Check

## Objectif du projet

Ce projet met en œuvre un contrôle périodique simulé à l'aide de Prefect.

Toutes les 30 secondes, une valeur aléatoire est générée afin de simuler une métrique de performance. Si cette valeur est inférieure à un seuil défini, une exception est levée pour représenter une dérive nécessitant un réentraînement du modèle.

Le projet illustre :

* la création de tâches Prefect ;
* la gestion automatique des retries ;
* l'utilisation des logs ;
* le déploiement d'un flow exécuté à intervalle régulier.

---

## Structure du projet

```text
.
├── flow.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## Fonction `check_random()`

### Objectif

Simuler un contrôle de performance en générant une valeur aléatoire comprise entre 0 et 1.

Si la valeur générée est inférieure à 0.5, la tâche est considérée comme en échec et déclenche une exception.

### Décorateur Prefect

```python
@task(retries=2, retry_delay_seconds=5)
```

La tâche sera automatiquement relancée :

* jusqu'à 2 fois en cas d'échec ;
* avec un délai de 5 secondes entre chaque tentative.

### Paramètres

Aucun.

### Retour

| Type  | Description              |
| ----- | ------------------------ |
| float | Valeur aléatoire générée |

### Étapes

1. Génération d'une valeur aléatoire.
2. Affichage de la valeur dans les logs.
3. Vérification du seuil de 0.5.
4. Déclenchement d'une erreur si le seuil n'est pas atteint.
5. Retour de la valeur si le contrôle est valide.

### Exemple de comportement

```text
Valeur tirée : 0.742
OK : pas besoin de retrain.
```

ou

```text
Valeur tirée : 0.214
Dérive détectée : retrain nécessaire.
```

---

## Flow `periodic_check()`

### Objectif

Orchestrer l'exécution du contrôle périodique.

### Paramètres

Aucun.

### Retour

Aucun.

### Étapes

1. Démarrage du flow.
2. Exécution de la tâche `check_random()`.
3. Récupération de la valeur retournée.
4. Journalisation du résultat final.

### Schéma d'exécution

```text
periodic_check
       |
       v
  check_random
       |
       v
   résultat
```

---

## Exécution du projet

### Installation des dépendances

```bash
pip install -r requirements.txt
```

Exemple de contenu du fichier `requirements.txt` :

```text
prefect
```

---

### Lancement du flow

```bash
python flow.py
```

---

## Déploiement Prefect

Le flow est exposé via :

```python
periodic_check.serve(
    name="every-30s",
    interval=30,
)
```

### Paramètres

| Paramètre | Valeur    | Description                      |
| --------- | --------- | -------------------------------- |
| name      | every-30s | Nom du déploiement               |
| interval  | 30        | Exécution toutes les 30 secondes |

### Fonctionnement

Une fois démarré :

1. Prefect crée un déploiement nommé `every-30s`.
2. Le flow est exécuté automatiquement toutes les 30 secondes.
3. Les résultats sont visibles dans l'interface Prefect.

---

## Variables d'environnement

Les variables suivantes sont définies au démarrage :

### PYTHONIOENCODING

```text
utf-8
```

Permet de garantir un affichage correct des caractères accentués dans les logs.

### PREFECT_API_URL

```text
http://127.0.0.1:4200/api
```

Adresse du serveur Prefect utilisé pour stocker les exécutions et afficher le suivi dans l'interface web.

---

## Gestion des erreurs

Si la valeur générée est inférieure à 0.5 :

1. Une exception `ValueError` est levée.
2. Prefect relance automatiquement la tâche.
3. Jusqu'à deux nouvelles tentatives sont effectuées.
4. Si toutes les tentatives échouent, le flow est marqué comme échoué.

---

## Rappels Objectifs pédagogiques

Ce projet permet d'utiliser :

* les tâches Prefect (`@task`) ;
* les flows Prefect (`@flow`) ;
* la gestion automatique des retries ;
* la journalisation avec `get_run_logger()` ;
* les déploiements périodiques ;
* le suivi d'exécution via l'interface Prefect;
* la conteneurisation avec docker et l'orchestration de conteneurs multiples (yml) .
