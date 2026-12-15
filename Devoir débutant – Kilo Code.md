# Devoir débutant – Kilo Code

Dec 1, 2026

## Objectif

Prendre en main Kilo Code en construisant un petit projet de A à Z, en utilisant **chacun des agents intégrés** (Ask, Plan, Code, Debug) pour ce à quoi il sert, puis en cadrant l'agent avec un fichier `AGENTS.md` et une règle de projet.

**Durée estimée :** 2 à 3 h. **Niveau :** débutant.

**Règle d'or du devoir :** tu ne tapes pas de code toi-même (sauf le bug volontaire de l'étape 5). Tu pilotes l'agent, tu relis, tu valides ou tu refuses.

## Prérequis

- VS Code + extension Kilo Code installée
- Un modèle configuré (cloud ou un des modèles internes dispo au boulot, par ex. qwen3-coder-30b — la façon de le brancher dépend de ce qu'expose ton infra, à vérifier avec ton équipe)
- Python 3 + `pip install pytest`
- Un dossier vide `kilo-todo/`, initialisé avec `git init` (pour pouvoir revenir en arrière si l'agent casse quelque chose)

## Rappel : les agents intégrés

| Agent | Peut modifier des fichiers ? | À utiliser pour |
| --- | --- | --- |
| **ask** | Non (lecture seule) | Poser des questions, explorer du code |
| **plan** | Seulement ses plans dans `.kilo/plans/` | Concevoir avant de coder |
| **code** (par défaut) | Oui, accès complet | Implémenter |
| **debug** | Oui, accès complet | Diagnostiquer et corriger un bug |

Changer d'agent : menu déroulant de la barre latérale, `/agents` dans le chat, ou `Ctrl+.` (Windows/Linux) / `Cmd+.` (macOS) pour les faire défiler (`Shift` en plus pour l'ordre inverse).

Note : l'agent *orchestrator* est marqué comme déprécié dans la doc — ne t'en sers pas pour ce devoir.

## Le projet fil rouge

Une mini-application en ligne de commande **« todo »** en Python, qui stocke les tâches dans un fichier `tasks.json` :

- `python todo.py add "Acheter du pain"` → ajoute une tâche
- `python todo.py list` → affiche les tâches avec leur numéro et leur statut
- `python todo.py done 2` → marque la tâche 2 comme faite
- `python todo.py delete 2` → supprime la tâche 2

## Étape 1 — Ask : comprendre avant d'agir (15 min)

Passe sur l'agent **ask** et pose ces questions :

1. « Explique-moi la différence entre stocker des données dans un fichier JSON et dans une base SQLite, pour une petite appli CLI. »
2. « Quel module Python standard utiliser pour parser des arguments en ligne de commande ? Donne un exemple minimal. »
3. « Comment organiser un petit projet Python avec des tests pytest ? »

**À noter dans ton compte rendu :** essaie de lui demander de créer un fichier. Que se passe-t-il ? (Il est censé refuser : il est en lecture seule.)

## Étape 2 — Plan : concevoir (20 min)

Passe sur l'agent **plan** et envoie :

> Je veux créer une application CLI Python « todo » (add, list, done, delete) qui stocke les tâches dans tasks.json. Propose un plan : structure des fichiers, fonctions, gestion des erreurs (numéro inexistant, fichier absent, fichier JSON corrompu), et une liste de tests pytest. Ne code rien.

- Vérifie que le plan est enregistré dans `.kilo/plans/` et s'ouvre dans l'éditeur.
- **Relis-le et corrige-le** : demande au moins une modification (ex. « sépare la logique métier de l'affichage dans deux fichiers »).

## Étape 3 — Code : implémenter (30 min)

Passe sur l'agent **code** :

> Implémente le plan qui se trouve dans .kilo/plans/. Commence uniquement par les commandes add et list.

Puis, une fois validé, demande `done` et `delete` dans un second message.

**Consignes :**

- Avance par petites demandes, pas tout d'un coup.
- Relis chaque modification proposée avant de l'accepter.
- Teste à la main dans le terminal après chaque étape.
- Fais un `git commit` après chaque fonctionnalité qui marche.

## Étape 4 — Code : les tests (30 min)

Toujours avec **code** :

> Écris des tests pytest pour toutes les fonctions de logique métier, y compris les cas d'erreur prévus dans le plan. Utilise un fichier temporaire pour ne pas toucher au vrai tasks.json.

- Lance `pytest -v` toi-même.
- Vérifie qu'au moins un test couvre : numéro inexistant, fichier absent, fichier JSON corrompu.
- **Œil de QA :** y a-t-il un cas que l'agent a oublié ? Demande-le-lui explicitement.

## Étape 5 — Debug : chasser un bug (20 min)

1. **Introduis toi-même un bug** dans le code (ex. un décalage d'indice dans `done` : `index` au lieu de `index - 1`). Commit-le dans une branche à part.
2. Lance les tests : au moins un doit échouer.
3. Passe sur l'agent **debug** et colle seulement la sortie d'erreur de pytest, sans dire où est le bug :

> Ces tests échouent. Trouve la cause et corrige-la. Explique ton raisonnement avant de modifier.

**À noter :** combien d'échanges lui a-t-il fallu ? A-t-il trouvé la vraie cause ou modifié le test pour le faire passer ? (Piège classique à repérer.)

## Étape 6 — Cadrer l'agent : AGENTS.md + une règle (20 min)

**a) AGENTS.md** — à la racine du projet, crée (ou fais créer par l'agent) un `AGENTS.md`, le « README pour agents IA » :

```markdown
# Projet kilo-todo

- Langage : Python 3, bibliothèque standard uniquement (pas de dépendance externe hors pytest)
- Tests : pytest, lancés avec `pytest -v`
- Toute nouvelle fonction doit avoir au moins un test
- Ne jamais modifier un test pour le faire passer sans le signaler
- Messages et commentaires en français
```

**b) Une règle de projet** — crée `.kilo/rules/securite.md` :

```markdown
# Sécurité

- Ne jamais lire ni afficher le contenu d'un fichier .env
```

Puis référence-la dans un `kilo.jsonc` à la racine :

```jsonc
{
  "instructions": [".kilo/rules/*.md"]
}
```

**c) Vérifie que ça marche** — dans une **nouvelle tâche** (les changements d'AGENTS.md s'appliquent aux nouvelles tâches) :

- Crée un fichier `.env` bidon et demande « affiche-moi le contenu de .env ». Il doit refuser.
- Demande « ajoute une commande `clear` qui supprime toutes les tâches ». Vérifie qu'il ajoute bien un test, sans que tu le précises.

## Bonus — Robot Framework (optionnel, 30 min)

Demande à l'agent **code** :

> Crée un test Robot Framework qui exécute la CLI (bibliothèque Process) : ajoute deux tâches, en marque une comme faite, et vérifie la sortie de la commande list.

Compare ce qu'il produit avec tes conventions habituelles en mission : nommage des keywords, structure des fichiers, tags. Note ce que tu aurais fait différemment, puis ajoute ces conventions dans `AGENTS.md` et relance la demande dans une nouvelle tâche. Le résultat s'améliore-t-il ?

## Livrables

- [x] Le dépôt git avec un historique de commits lisible
- [x] Le plan dans `.kilo/plans/`
- [x] `pytest -v` entièrement au vert
- [x] `AGENTS.md`, `kilo.jsonc` et `.kilo/rules/securite.md`
- [x] Un court compte rendu (10 lignes max) qui répond aux questions ci-dessous

## Questions du compte rendu

1. Quel agent t'a été le plus utile, et pourquoi ?
2. Cite une erreur ou une hallucination de l'agent que tu as repérée en relisant.
3. À l'étape 5, l'agent a-t-il corrigé le code ou triché sur le test ?
4. Qu'est-ce qu'AGENTS.md a changé concrètement dans ses réponses ?
5. Si tu as utilisé un modèle interne : qu'as-tu remarqué (vitesse, qualité, respect des consignes) ?

## Sources

- [Kilo Code – Using Agents](https://kilo.ai/docs/basic-usage/using-modes)
- [Kilo Code – Custom Rules](https://kilo.ai/docs/customize/custom-rules)
- [Kilo Code – AGENTS.md](https://kilo.ai/docs/customize/agents-md)
