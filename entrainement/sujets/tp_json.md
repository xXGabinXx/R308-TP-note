<div class="couverture" markdown="1">

# R3.08 — TP d'entraînement : JSON

**Sauvegarder et restaurer les objets du TP noté (Artisan, Ouvrage, OuvrageExceptionnel)**

La partie 4 du TP noté demandait seulement de sauvegarder un `Artisan`. Ce TP va plus loin : on comprend vraiment ce que JSON accepte, on gère les fichiers abîmés, on restaure un objet de la bonne classe, et on évite de dupliquer un artisan qui travaille sur deux chantiers.

| Partie | Contenu | Durée |
|---|---|---|
| 1 | Échauffement : prévoir ce que JSON fait aux types Python | 15 min |
| 2 | `Artisan` : `vers_dict`, `depuis_dict` (`@classmethod`), fichiers invalides | 30 min |
| 3 | `Ouvrage` : objets imbriqués, champ `"type"` | 25 min |
| 4 | `OuvrageExceptionnel` : héritage et restauration de la bonne classe | 25 min |
| 5 | Défi : une `Entreprise` sans artisans en double | 30 min |

**Point de départ** : crée un fichier `tp_json.py` et recopie dedans tes classes `Artisan`, `Ouvrage` et `OuvrageExceptionnel` du TP noté, **sans** la partie sérialisation (pas de `sauvegarde` ni de `restauration_artisan`). Tu vas la refaire entièrement.

**Règles** : mêmes critères que le TP noté (style objet, noms et messages à la lettre, lisibilité, types sur toutes les fonctions et méthodes). Tous les exemples ont été vérifiés : ton code doit donner exactement le même affichage. Tous les fichiers sont ouverts avec `encoding="utf-8"` et écrits avec `ensure_ascii=False, indent=2`.

</div>

<div class="saut"></div>

## Partie 1 — Échauffement : ce que JSON fait aux types Python

Pour chaque ligne, **écris sur papier ce que tu penses obtenir**, puis vérifie dans la console Python. Ne regarde la colonne « à retenir » qu'après.

```text
>>> import json
>>> json.dumps({"a": (1, 2), 3: None, "ok": True})
>>> json.loads(json.dumps({"a": (1, 2), 3: None, "ok": True}))
>>> json.dumps({1, 2})
>>> json.dumps(Artisan("Ève", "placo", 2))
>>> json.dumps("Ève")
>>> json.dumps("Ève", ensure_ascii=False)
>>> type(json.dumps([1, 2]))
```

Puis réponds à ces questions dans un commentaire en haut de ton fichier :

1. Le dictionnaire de départ avait une clé `3` (un entier). Que devient-elle après un aller-retour `dumps` puis `loads` ? Pourquoi est-ce dangereux pour un attribut comme `besoins: dict[str, int]` si un jour ses clés étaient des entiers ?
2. Le tuple `(1, 2)` revient sous quelle forme ? Est-ce le même type ?
3. Pourquoi `json.dumps` refuse-t-il un `Artisan` alors qu'il accepte un `dict` ? Qu'est-ce que ça impose de faire avant toute sauvegarde ?
4. Quelle est la différence entre `json.dump` et `json.dumps`, et entre `json.load` et `json.loads` ?

| Python | JSON | À retenir |
|---|---|---|
| `dict` | objet `{}` | les clés deviennent **toujours** des chaînes |
| `list`, `tuple` | tableau `[]` | un tuple revient en **liste** |
| `str`, `int`, `float` | chaîne, nombre | |
| `True` / `False` / `None` | `true` / `false` / `null` | |
| `set`, objets de tes classes | — | **`TypeError`** : non sérialisable |

<div class="saut"></div>

## Partie 2 — Artisan : aller-retour complet

### 2.1 Vers un dictionnaire et retour

1. Ajoute la méthode `vers_dict()`, qui renvoie `{"nom": ..., "specialite": ..., "experience": ...}`. Attention : la clé est bien `"experience"`, pas `"_experience"`.
2. Ajoute une **méthode de classe** `depuis_dict(donnees)` (décorateur `@classmethod`, premier paramètre `cls` au lieu de `self`) qui reconstruit un `Artisan` en appelant le constructeur. Elle renvoie l'objet créé.
3. Si une clé manque dans le dictionnaire, Python lève une `KeyError`. Attrape-la dans `depuis_dict` et lève à la place une `ValueError` avec le message exact ci-dessous. Une mauvaise valeur (expérience en `str`, par exemple) doit, elle, être refusée **par le constructeur**, sans code en plus.

```text
>>> jos = Artisan("Josiane", "menuiserie", 19)
>>> jos.vers_dict()
{'nom': 'Josiane', 'specialite': 'menuiserie', 'experience': 19}
>>> print(Artisan.depuis_dict({"nom": "Nino", "specialite": "peinture", "experience": 2}))
Nino, spécialité peinture, 2 an(s) d'expérience
>>> Artisan.depuis_dict({"nom": "Nino", "experience": 2})
ValueError: donnée invalide, clé manquante : 'specialite'
>>> Artisan.depuis_dict({"nom": "Nino", "specialite": "peinture", "experience": "2"})
TypeError: l'expérience doit être un entier, pas str
```

Question : pourquoi passer par le constructeur dans `depuis_dict` plutôt que de remplir `_experience` directement ?

### 2.2 Fichiers

1. `sauvegarde(nom_fichier)` écrit `vers_dict()` dans le fichier.
2. Écris une **fonction** `lire_json(nom_fichier)` qui ouvre le fichier et renvoie son contenu décodé. Si le contenu n'est pas du JSON valide, `json.load` lève une `json.JSONDecodeError` : transforme-la en `ValueError` avec le message exact ci-dessous. Un fichier **absent** lève `FileNotFoundError` : celle-là, on la laisse passer telle quelle.
3. Écris la fonction `restauration_artisan(nom_fichier)` en **une seule ligne**, grâce à `lire_json` et `depuis_dict`.

```text
>>> jos.anniversaire()
Joyeux anniversaire Josiane !
>>> jos.sauvegarde("josiane.json")
```

Contenu de `josiane.json` :

```text
{
  "nom": "Josiane",
  "specialite": "menuiserie",
  "experience": 20
}
```

```text
>>> print(restauration_artisan("josiane.json"))
Josiane, spécialité menuiserie, 20 an(s) d'expérience
>>> restauration_artisan("casse.json")
ValueError: casse.json n'est pas un fichier JSON valide
>>> restauration_artisan("absent.json")
FileNotFoundError: [Errno 2] No such file or directory: 'absent.json'
```

Pour tester, crée `casse.json` à la main avec un contenu tronqué, par exemple `{"nom": "Nino", "specialite":`

<div class="saut"></div>

## Partie 3 — Ouvrage : des objets dans des objets

1. `Ouvrage.vers_dict()` renvoie un dictionnaire avec 4 clés : `"type"`, `"nom"`, `"besoins"`, `"artisans"`. `"artisans"` est la **liste des dictionnaires** des artisans (réutilise `Artisan.vers_dict`). `"type"` contient le nom de la classe de l'objet. Indice : **ne l'écris pas en dur**, `type(self).__name__` donne `"Ouvrage"` pour un `Ouvrage`… et autre chose pour une classe fille.
2. `Ouvrage.depuis_dict(donnees)` (méthode de classe) recrée l'ouvrage. Les besoins et les artisans doivent être ajoutés **avec les méthodes** `ajouter_besoin` et `ajouter_artisan`, pas en remplissant les attributs directement. Tu comprendras pourquoi dans la partie 4.
3. `Ouvrage.sauvegarde(nom_fichier)`.

```text
>>> ch = Ouvrage("Chantier salle 3140")
>>> ch.ajouter_artisan(Artisan("Ève", "placo", 2))
>>> ch.ajouter_artisan(Artisan("John", "élec", 14))
>>> ch.ajouter_besoin("placo", 1)
>>> ch.ajouter_besoin("peinture", 1)
>>> ch.sauvegarde("chantier.json")
```

Contenu de `chantier.json` :

```text
{
  "type": "Ouvrage",
  "nom": "Chantier salle 3140",
  "besoins": {
    "placo": 1,
    "peinture": 1
  },
  "artisans": [
    {
      "nom": "Ève",
      "specialite": "placo",
      "experience": 2
    },
    {
      "nom": "John",
      "specialite": "élec",
      "experience": 14
    }
  ]
}
```

```text
>>> ch2 = Ouvrage.depuis_dict(lire_json("chantier.json"))
>>> ch2.nom, len(ch2.artisans), ch2.besoins, ch2.verif_besoins()
('Chantier salle 3140', 2, {'placo': 1, 'peinture': 1}, False)
>>> ch2.artisans[0] is ch.artisans[0]
False
```

Question : la dernière ligne affiche `False`. Les deux artisans ont pourtant le même nom, la même spécialité et la même expérience. Qu'est-ce que `is` compare ? Garde cette réponse en tête pour la partie 5.

<div class="saut"></div>

## Partie 4 — OuvrageExceptionnel : restaurer la bonne classe

1. Redéfinis `vers_dict()` dans `OuvrageExceptionnel` : appelle la version du parent avec `super()`, puis ajoute la clé `"niveau"`. Tu ne dois **pas** réécrire la ligne du `"type"` : si tu as suivi l'indice de la partie 3, il vaut déjà `"OuvrageExceptionnel"`.
2. Redéfinis `depuis_dict()` : le constructeur a besoin du niveau en plus du nom. Évite de recopier la boucle qui ajoute besoins et artisans : déplace-la dans une méthode commune (par exemple une méthode statique `_remplir(ouvrage, donnees)` dans `Ouvrage`) que les deux `depuis_dict` utilisent.
3. Écris une fonction `restauration_ouvrage(nom_fichier)` qui lit le fichier, regarde la clé `"type"` et renvoie un objet **de la bonne classe**. Type inconnu ou absent : `ValueError` avec le message ci-dessous. Indice propre : un dictionnaire `{"Ouvrage": Ouvrage, "OuvrageExceptionnel": OuvrageExceptionnel}` évite une suite de `if`.

```text
>>> chat = OuvrageExceptionnel("Restauration château", 10)
>>> chat.ajouter_artisan(Artisan("Josiane", "élec", 17))
>>> chat.sauvegarde("chateau.json")
>>> c2 = restauration_ouvrage("chateau.json")
>>> type(c2).__name__, c2.niveau
('OuvrageExceptionnel', 10)
>>> restauration_ouvrage("chantier.json").__class__.__name__
'Ouvrage'
```

**Fichier modifié à la main.** Ouvre `chateau.json`, ajoute à la main l'artisane `{"nom": "Lulu", "specialite": "placo", "experience": 4}` dans la liste des artisans, et enregistre sous `triche.json`. Puis copie `chateau.json` en `inconnu.json` en remplaçant le type par `"Garage"`.

```text
>>> restauration_ouvrage("triche.json")
ValueError: Lulu, spécialité placo, 4 an(s) d'expérience n'a pas le niveau pour cet ouvrage
>>> restauration_ouvrage("inconnu.json")
ValueError: type d'ouvrage inconnu : Garage
```

Question : pourquoi Lulu est-elle refusée **sans que tu aies écrit une seule ligne de vérification dans `depuis_dict`** ? C'est la raison du point 2 de la partie 3.

<div class="saut"></div>

## Partie 5 — Défi : une entreprise sans artisans en double

Une `Entreprise` a un `nom`, une liste `artisans` (tous ses salariés) et une liste `ouvrages`. Le **même artisan** peut travailler sur **plusieurs** ouvrages.

```text
>>> ent = Entreprise("BTP Manche")
>>> jos = Artisan("Josiane", "élec", 17)
>>> eve = Artisan("Ève", "placo", 2)
>>> ent.embaucher(jos)
>>> ent.embaucher(eve)
>>> salle = Ouvrage("Salle 3140")
>>> salle.ajouter_artisan(jos)
>>> salle.ajouter_artisan(eve)
>>> chateau = OuvrageExceptionnel("Château", 10)
>>> chateau.ajouter_artisan(jos)            # Josiane est sur les deux chantiers
>>> ent.ajouter_ouvrage(salle)
>>> ent.ajouter_ouvrage(chateau)
```

**5.1 Constater le problème.** Si on sauvegarde chaque ouvrage avec son `vers_dict()`, Josiane est écrite **deux fois**. Au chargement, on obtient **deux objets Josiane** différents :

```text
>>> s2 = Ouvrage.depuis_dict(salle.vers_dict())
>>> c2 = OuvrageExceptionnel.depuis_dict(chateau.vers_dict())
>>> s2.artisans[0] is c2.artisans[0]
False
>>> s2.artisans[0].anniversaire()
Joyeux anniversaire Josiane !
>>> c2.artisans[0].experience          # la Josiane du château n'a pas vieilli !
17
```

Écris en commentaire pourquoi c'est un vrai bug pour l'entreprise.

**5.2 La solution.** Écris la classe `Entreprise` (méthodes `embaucher`, `ajouter_ouvrage`, `sauvegarde`) et la fonction `restauration_entreprise(nom_fichier)` en suivant ce principe : les artisans sont écrits **une seule fois**, dans la liste `"artisans"`, et chaque ouvrage ne stocke que leurs **positions** dans cette liste (indice : `liste.index(objet)`). Structure attendue (mise en forme simplifiée) :

```text
{
  "nom": "BTP Manche",
  "artisans": [ {Josiane...}, {Ève...} ],
  "ouvrages": [
    {"type": "Ouvrage", "nom": "Salle 3140",
     "besoins": {}, "artisans": [0, 1]},
    {"type": "OuvrageExceptionnel", "nom": "Château",
     "besoins": {}, "artisans": [0], "niveau": 10}
  ]
}
```

Au chargement : on recrée d'abord **tous** les artisans, puis chaque ouvrage, en lui ajoutant les artisans **déjà créés** qui correspondent à ses positions.

```text
>>> ent.sauvegarde("entreprise.json")
>>> r = restauration_entreprise("entreprise.json")
>>> r.ouvrages[0].artisans[0] is r.ouvrages[1].artisans[0]
True
>>> r.ouvrages[0].artisans[0].anniversaire()
Joyeux anniversaire Josiane !
>>> r.ouvrages[1].artisans[0].experience     # même objet : elle a vieilli partout
18
```

**Pour aller plus loin** : que se passe-t-il si un ouvrage contient un artisan qui n'a pas été embauché par l'entreprise ? Choisis un comportement (erreur claire ou embauche automatique), justifie-le en commentaire, et implémente-le.
