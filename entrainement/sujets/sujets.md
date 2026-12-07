<div class="couverture" markdown="1">

# R3.08 — Sujets d'entraînement

**Consolidation de la programmation — Python orienté objet**

5 exercices, chacun construit différemment et centré sur une notion nouvelle par rapport au TP noté.

| Exercice | Thème | Notions travaillées | Durée |
|---|---|---|---|
| A | Formes géométriques | classe mère abstraite, polymorphisme, méthode statique, `__lt__` | 1h |
| B | Fraction | surcharge des opérateurs `+ - * / == <`, objet immuable, `__float__` | 1h |
| C | Comptes bancaires | exception personnalisée, attribut de classe, objets qui agissent l'un sur l'autre | 1h |
| D | Parc de machines | lecture d'un CSV, objets imbriqués sur 3 niveaux, recherche, rapport | 1h |
| E | Table de routage | calcul binaire sur les IP, plus long préfixe, `__iter__`, simulation entre routeurs | 1h30 |

**Critères de notation (identiques au TP noté)**

- Style orienté objet vu en cours.
- Exactement ce qui est demandé : noms d'attributs, de méthodes et messages à la lettre.
- Code lisible.
- Types indiqués sur toutes les fonctions et méthodes, retour compris (`-> None`).

**Méthode** : un fichier par exercice, avec un bloc `if __name__ == "__main__":` qui rejoue les exemples avec des `print`. Les exemples sont vérifiés : ton code doit donner exactement le même affichage.

</div>

<div class="saut"></div>

## Exercice A — Formes géométriques (polymorphisme)

Notion travaillée : une méthode écrite **une seule fois** dans la classe mère, qui marche pour toutes les classes filles. Une liste mélangée de formes est traitée avec le même code, sans jamais tester le type.

```text
Forme                      Cercle(Forme)        Rectangle(Forme)      Carre(Rectangle)
+ nom: str                 + rayon: float       + largeur: float      (pas d'attribut en plus)
+ aire() -> float          + aire()             + hauteur: float
+ perimetre() -> float     + perimetre()        + aire()              Triangle(Forme)
+ __str__() -> str                              + perimetre()         + a, b, c: float
+ __lt__(Forme) -> bool                                               + aire()
                                                                      + perimetre()
```

### Partie 1 — La classe Forme

1. Le constructeur prend un argument `nom` (str) et crée l'attribut `nom`.
2. `aire()` et `perimetre()` lèvent une `NotImplementedError` : une `Forme` « tout court » ne sait pas se calculer, ce sont les classes filles qui le feront.
3. `__str__` est écrit **ici, et nulle part ailleurs**. Il affiche le nom, l'aire et le périmètre avec 2 décimales :

```text
Cercle : aire = 78.54, périmètre = 31.42
```

4. `__lt__` : une forme est « plus petite » qu'une autre si son aire est plus petite.
5. Ajoutez une **méthode statique** `_verifier_dimension(valeur)` qui lève `TypeError` si la valeur n'est ni un `int` ni un `float` (les `bool` sont refusés) et `ValueError` si elle est inférieure ou égale à 0. Les classes filles l'utiliseront pour toutes leurs dimensions.

### Partie 2 — Cercle et Rectangle

1. `Cercle(rayon)` : appelle le constructeur parent avec le nom `"Cercle"`, vérifie le rayon, puis redéfinit `aire()` et `perimetre()` (utilisez `math.pi`).
2. `Rectangle(largeur, hauteur)` : même principe, nom `"Rectangle"`.

```text
>>> print(Cercle(5))
Cercle : aire = 78.54, périmètre = 31.42
>>> print(Rectangle(4, 3))
Rectangle : aire = 12.00, périmètre = 14.00
>>> Rectangle(4, -1)
ValueError: la dimension doit être strictement positive (reçu : -1)
```

### Partie 3 — Carre et Triangle

1. `Carre(cote)` hérite de **`Rectangle`**, pas de `Forme`. Il ne redéfinit ni `aire()` ni `perimetre()`. Son nom doit être `"Carré"`.
2. `Triangle(a, b, c)` hérite de `Forme`. Si un côté est supérieur ou égal à la somme des deux autres, le triangle n'existe pas : `ValueError`. L'aire se calcule avec la formule de Héron, où *p* est le demi-périmètre :

<p class="formule"><i>p</i> = (<i>a</i> + <i>b</i> + <i>c</i>) / 2 &nbsp;&nbsp;&nbsp;&nbsp; <i>Aire</i> = √( <i>p</i>(<i>p</i> − <i>a</i>)(<i>p</i> − <i>b</i>)(<i>p</i> − <i>c</i>) )</p>

```text
>>> print(Carre(2))
Carré : aire = 4.00, périmètre = 8.00
>>> print(Triangle(3, 4, 5))
Triangle : aire = 6.00, périmètre = 12.00
>>> Triangle(1, 2, 10)
ValueError: les côtés 1, 2, 10 ne forment pas un triangle
>>> isinstance(Carre(2), Rectangle)
True
```

### Partie 4 — Fonctions sur une liste de formes

Ces trois fonctions sont écrites **en dehors** des classes. Elles ne doivent contenir aucun `isinstance` ni `type()` : c'est tout l'intérêt du polymorphisme.

1. `aire_totale(formes)` renvoie la somme des aires.
2. `plus_grande(formes)` renvoie la forme d'aire maximale. Réutilisez `__lt__` (indice : `max` sait l'utiliser).
3. `compter_par_type(formes)` renvoie un dictionnaire `{nom: nombre de formes de ce nom}`.

```text
>>> formes = [Cercle(5), Rectangle(4, 3), Carre(2), Triangle(3, 4, 5)]
>>> round(aire_totale(formes), 2)
100.54
>>> print(plus_grande(formes))
Cercle : aire = 78.54, périmètre = 31.42
>>> compter_par_type(formes + [Carre(1)])
{'Cercle': 1, 'Rectangle': 1, 'Carré': 2, 'Triangle': 1}
>>> for f in sorted(formes):
...     print(f.nom)
Carré
Triangle
Rectangle
Cercle
```

<div class="saut"></div>

## Exercice B — Fraction (surcharge des opérateurs)

Notion travaillée : les méthodes spéciales qui permettent d'écrire `f1 + f2`, `f1 * f2`, `f1 == f2` ou `f1 < f2` sur vos propres objets. Une seule classe, mais chaque opérateur a ses pièges.

```text
Fraction
+ num: int          (lecture seule)
+ den: int          (lecture seule)
+ __str__() -> str
+ __add__(Fraction | int) -> Fraction      + __eq__(object) -> bool
+ __sub__(Fraction | int) -> Fraction      + __lt__(Fraction) -> bool
+ __mul__(Fraction | int) -> Fraction      + __float__() -> float
+ __truediv__(Fraction | int) -> Fraction
```

### Partie 1 — Construction et simplification

1. Le constructeur prend deux entiers `num` et `den`. `TypeError` si ce ne sont pas des `int` (les `bool` sont refusés), `ZeroDivisionError` si `den` vaut 0.
2. La fraction est **toujours stockée simplifiée**, avec le signe au numérateur et un dénominateur positif. Utilisez `math.gcd`.
3. `num` et `den` sont en lecture seule : une fraction ne change jamais après sa création.
4. `__str__` affiche `num/den`, ou seulement `num` si le dénominateur vaut 1.

```text
>>> print(Fraction(6, -8))
-3/4
>>> print(Fraction(4, 2))
2
>>> Fraction(1, 0)
ZeroDivisionError: le dénominateur ne peut pas être nul
```

### Partie 2 — Opérations

1. `__add__`, `__sub__`, `__mul__` et `__truediv__` renvoient une **nouvelle** `Fraction`. Les deux fractions de départ ne sont pas modifiées.
2. Diviser par une fraction nulle lève une `ZeroDivisionError`.
3. L'opérande de droite peut aussi être un `int` : `Fraction(1, 2) + 1` doit marcher. Écrivez une méthode statique `_convertir(valeur)` qui transforme un `int` en `Fraction` et que les 4 opérations réutilisent.

```text
>>> print(Fraction(1, 2) + Fraction(1, 3))
5/6
>>> print(Fraction(2, 3) * Fraction(3, 4))
1/2
>>> print(Fraction(1, 2) + 1)
3/2
>>> print(Fraction(1, 2) - Fraction(1, 2))
0
>>> Fraction(1, 2) / Fraction(0, 5)
ZeroDivisionError: division par une fraction nulle
```

### Partie 3 — Comparaisons et conversion

1. `__eq__` : deux fractions sont égales si elles représentent le même nombre. Si l'autre objet n'est ni une `Fraction` ni un `int`, renvoyez `False`.
2. `__lt__` : sans passer par les `float`, pour éviter les erreurs d'arrondi. Indice : comparez des produits en croix.
3. `__float__` permet d'écrire `float(f)`.

```text
>>> Fraction(1, 2) == Fraction(2, 4)
True
>>> Fraction(3, 1) == 3
True
>>> Fraction(1, 3) < Fraction(1, 2)
True
>>> float(Fraction(3, 4))
0.75
>>> print(max([Fraction(1, 3), Fraction(5, 6), Fraction(1, 2)]))
5/6
```

### Partie 4 — Utilisation

Écrivez une fonction `serie_harmonique(n)` qui renvoie la somme exacte suivante, sous forme de `Fraction` :

<p class="formule"><i>H<sub>n</sub></i> = 1 + 1/2 + 1/3 + … + 1/<i>n</i></p>

```text
>>> print(serie_harmonique(4))
25/12
>>> print(serie_harmonique(10))
7381/2520
```

<div class="saut"></div>

## Exercice C — Comptes bancaires (exception personnalisée, attribut de classe)

Notions travaillées : créer **sa propre exception**, un **attribut de classe** partagé par tous les objets, et deux objets qui **agissent l'un sur l'autre** (un virement modifie deux comptes à la fois).

```text
SoldeInsuffisant(Exception)   Compte                           CompteCourant(Compte)
+ compte: Compte              + nb_comptes: int  (de classe)   + decouvert: float
+ montant: float              + titulaire: str                 + retirer(float)
                              + numero: str      (lecture)
                              + solde: float     (lecture)     CompteEpargne(Compte)
                              + historique: list[str]          + taux: float
                              + __str__() -> str               + ajouter_interets()
                              + deposer(float)
                              + retirer(float)
                              + virer(float, Compte)
```

### Partie 1 — L'exception et le compte

1. Créez `SoldeInsuffisant`, qui hérite de `Exception`. Son constructeur prend le compte et le montant demandé, les garde en attributs, et appelle le constructeur parent avec le message :

```text
solde insuffisant sur FR-0001 : 70.00 € disponibles, 500.00 € demandés
```

2. `Compte` a un **attribut de classe** `nb_comptes`, qui vaut 0 au départ et augmente de 1 à chaque compte créé.
3. Le constructeur prend seulement `titulaire` (str). Il crée :
    - `numero` en lecture seule, construit à partir de `nb_comptes` : `FR-0001`, `FR-0002`… (indice : `f"{n:04d}"`) ;
    - `solde` en lecture seule, à `0.0` ;
    - `historique`, une liste vide.
4. `__str__` donne `FR-0001 (Gabin) : 0.00 €`.

### Partie 2 — Opérations

1. `deposer(montant)` : `ValueError` si le montant est inférieur ou égal à 0. Sinon le solde augmente, et on ajoute `"dépôt +100.00"` à l'historique.
2. `retirer(montant)` : même vérification, puis `SoldeInsuffisant` si le montant dépasse le solde. L'historique reçoit `"retrait -30.00"`.
3. `virer(montant, destinataire)` : retire du compte et dépose sur le destinataire. Si le retrait échoue, **rien ne doit changer** sur aucun des deux comptes, historiques compris. Les historiques reçoivent `"virement vers FR-0002 -30.00"` et `"virement de FR-0001 +30.00"`, et **pas** de ligne « dépôt » ou « retrait » en plus.

```text
>>> g = Compte("Gabin")
>>> a = Compte("Alice")
>>> g.deposer(100)
>>> g.virer(30, a)
>>> print(g)
FR-0001 (Gabin) : 70.00 €
>>> g.retirer(500)
SoldeInsuffisant: solde insuffisant sur FR-0001 : 70.00 € disponibles, 500.00 € demandés
>>> g.historique
['dépôt +100.00', 'virement vers FR-0002 -30.00']
>>> a.historique
['virement de FR-0001 +30.00']
>>> Compte.nb_comptes
2
```

### Partie 3 — CompteCourant et CompteEpargne

1. `CompteCourant(titulaire, decouvert)` : redéfinit `retirer` pour autoriser un solde négatif jusqu'à `-decouvert`. Au-delà, `SoldeInsuffisant` (le montant disponible affiché inclut le découvert).
2. **Sans réécrire `virer`**, un virement depuis un `CompteCourant` doit lui aussi profiter du découvert. Si ce n'est pas le cas, revois comment `virer` fait son retrait.
3. `CompteEpargne(titulaire, taux)` : `ajouter_interets()` ajoute `solde × taux` au solde, avec la ligne `"intérêts +1.50"` dans l'historique.

```text
>>> cc = CompteCourant("Gabin", 200)
>>> cc.retirer(150)
>>> print(cc)
FR-0003 (Gabin) : -150.00 €
>>> cc.retirer(100)
SoldeInsuffisant: solde insuffisant sur FR-0003 : 50.00 € disponibles, 100.00 € demandés
>>> ep = CompteEpargne("Gabin", 0.03)
>>> ep.deposer(50)
>>> ep.ajouter_interets()
>>> print(ep)
FR-0004 (Gabin) : 51.50 €
```

### Partie 4 — Gérer l'erreur proprement

Écrivez une fonction `virements_du_mois(liste)`, où `liste` contient des tuples `(source, destinataire, montant)`. Elle effectue chaque virement. Quand un virement échoue, elle **ne s'arrête pas** : elle attrape `SoldeInsuffisant`, affiche `"refusé : "` suivi du message, et passe au suivant. Elle renvoie le nombre de virements réussis.

```text
>>> virements_du_mois([(g, a, 10), (ep, g, 1000), (a, g, 5)])
refusé : solde insuffisant sur FR-0004 : 51.50 € disponibles, 1000.00 € demandés
2
```

<div class="saut"></div>

## Exercice D — Parc de machines (CSV, objets imbriqués)

Notions travaillées : construire des objets à partir d'un **fichier CSV** qu'on n'a pas écrit soi-même, et parcourir des objets **imbriqués sur trois niveaux** : un site contient des baies, une baie contient des équipements.

```text
Equipement                Baie                               Site
+ nom: str                + nom: str                         + nom: str
+ modele: str             + equipements: list[Equipement]    + ville: str
+ ip: str                 + ajouter(Equipement)              + baies: dict[str, Baie]
+ etat: str               + __len__() -> int                 + baie(str) -> Baie
+ __str__() -> str        + en_panne() -> list[Equipement]   + nb_equipements() -> int
                                                             + en_panne() -> list[Equipement]
```

Enregistrez ce contenu dans un fichier `parc.csv` :

```text
site,ville,baie,equipement,modele,ip,etat
NRO-SLO,Saint-Lô,B1,OLT-01,Huawei MA5800,10.50.1.1,OK
NRO-SLO,Saint-Lô,B1,SW-01,Cisco C9300,10.50.1.2,OK
NRO-SLO,Saint-Lô,B2,OLT-02,Huawei MA5800,10.50.1.3,PANNE
NRO-CHE,Cherbourg,B1,OLT-01,Nokia FX-8,10.60.1.1,MAINTENANCE
NRO-CHE,Cherbourg,B1,RT-01,Cisco ASR920,10.60.1.254,OK
NRO-CHE,Cherbourg,B3,SW-02,Cisco C9300,10.60.1.2,PANNE
NRO-AVR,Avranches,B1,OLT-01,Huawei MA5800,10.70.1.1,OK
```

### Partie 1 — Equipement

1. Constructeur à quatre chaînes : `nom`, `modele`, `ip`, `etat`.
2. `etat` doit valoir `"OK"`, `"PANNE"` ou `"MAINTENANCE"` : `ValueError` sinon. Rangez les trois valeurs autorisées dans un **attribut de classe** `ETATS`, pas en dur dans le `if`.
3. `__str__` donne `OLT-02 [Huawei MA5800] 10.50.1.3 - PANNE`.

### Partie 2 — Baie et Site

1. `Baie(nom)` : `ajouter(eq)`, `__len__` (nombre d'équipements) et `en_panne()`, qui renvoie la liste des équipements dont l'état est `"PANNE"`.
2. `Site(nom, ville)` : `baies` est un **dictionnaire** `{nom de baie: Baie}`, vide au départ.
3. `Site.baie(nom)` renvoie la baie de ce nom. Si elle n'existe pas encore, elle la **crée**, l'enregistre dans `baies`, puis la renvoie.
4. `Site.nb_equipements()` et `Site.en_panne()` parcourent toutes les baies du site. Réutilisez les méthodes de `Baie`.

### Partie 3 — Chargement du CSV

Écrivez une fonction `charger_parc(nom_fichier)` qui renvoie un dictionnaire `{nom de site: Site}`. Utilisez `csv.DictReader` : chaque ligne devient un dictionnaire dont les clés sont les noms de colonnes. Un site n'est créé que la première fois qu'il apparaît. Pensez à l'encodage, à cause de « Saint-Lô ».

```text
>>> sites = charger_parc("parc.csv")
>>> len(sites)
3
>>> sites["NRO-CHE"].nb_equipements()
3
>>> len(sites["NRO-SLO"].baie("B1"))
2
>>> for eq in sites["NRO-CHE"].en_panne():
...     print(eq)
SW-02 [Cisco C9300] 10.60.1.2 - PANNE
```

### Partie 4 — Recherche et rapport

1. `rechercher_ip(sites, ip)` renvoie l'équipement qui a cette adresse, ou `None`. Il faut traverser les trois niveaux.
2. `rapport(sites, nom_fichier)` écrit un fichier texte avec une ligne par site, dans l'ordre du CSV :

```text
NRO-SLO (Saint-Lô) : 3 équipement(s), 1 en panne
NRO-CHE (Cherbourg) : 3 équipement(s), 1 en panne
NRO-AVR (Avranches) : 1 équipement(s), 0 en panne
```

```text
>>> print(rechercher_ip(sites, "10.60.1.254"))
RT-01 [Cisco ASR920] 10.60.1.254 - OK
>>> print(rechercher_ip(sites, "1.1.1.1"))
None
```

<div class="saut"></div>

## Exercice E — Table de routage (calcul binaire, plus long préfixe, simulation)

Notions travaillées : manipuler les adresses IP **en binaire** avec les opérateurs `<<`, `>>`, `&` et `|`, coder l'algorithme du **plus long préfixe** qu'utilise un vrai routeur, rendre un objet **itérable** avec `__iter__`, et faire **circuler un paquet** entre plusieurs objets `Routeur` jusqu'à sa livraison, ou jusqu'à une erreur.

Interdit : le module `ipaddress`. Tout le calcul se fait sur des entiers.

```text
AucuneRoute(Exception)    Route                         TableRoutage
TTLExpire(Exception)      + reseau: int                 + routes: list[Route]
                          + prefixe: int                + ajouter(Route)
Paquet                    + passerelle: str             + chercher(str) -> Route | None
+ src: str                + interface: str              + __len__() -> int
+ dst: str                + metrique: int               + __iter__()
+ ttl: int                + correspond(str) -> bool
                          + __str__() -> str            Routeur
                                                        + nom: str
                                                        + ips: list[str]
                                                        + table: TableRoutage
                                                        + transmettre(Paquet) -> Route
```

### Partie 1 — Les adresses en binaire

Une adresse IPv4 est un entier sur 32 bits : chaque octet occupe 8 bits. Écrivez ces trois **fonctions** (pas des méthodes) :

1. `ip_vers_entier(ip)` : `"192.168.1.10"` → `3232235786`. `ValueError` si l'adresse n'a pas 4 parties ou si une partie n'est pas un nombre entre 0 et 255. Indice : décalez de 8 bits vers la gauche à chaque octet.
2. `entier_vers_ip(n)` : l'opération inverse. Indice : `(n >> 24) & 255` donne le premier octet.
3. `masque(prefixe)` : l'entier du masque de sous-réseau. `/24` donne `255.255.255.0`. Attention au cas `/0`.

```text
>>> ip_vers_entier("192.168.1.10")
3232235786
>>> entier_vers_ip(masque(24))
'255.255.255.0'
>>> entier_vers_ip(masque(20))
'255.255.240.0'
>>> masque(0)
0
>>> ip_vers_entier("192.168.1.300")
ValueError: adresse IP invalide : 192.168.1.300
```

### Partie 2 — Route

1. `Route(reseau, passerelle, interface, metrique=1)`. `reseau` est une chaîne CIDR comme `"192.168.1.0/24"` : le constructeur la découpe et stocke `reseau` **sous forme d'entier** et `prefixe` sous forme d'entier. `passerelle` vaut une adresse IP, ou `"direct"` pour un réseau directement connecté.
2. Si l'adresse donnée n'est pas une adresse de réseau (des bits « hôte » sont à 1), levez une `ValueError` qui propose la bonne adresse :

```text
>>> Route("192.168.1.5/24", "direct", "Gi0/0")
ValueError: 192.168.1.5/24 n'est pas une adresse de réseau (192.168.1.0/24 ?)
```

3. `correspond(ip)` renvoie `True` si l'adresse appartient au réseau de la route. Une seule ligne suffit avec `&`.
4. `__str__` :

```text
192.168.2.0/24 via 10.0.12.2 (Gi0/1) [métrique 1]
192.168.1.0/24 directement connecté (Gi0/0)
```

### Partie 3 — TableRoutage

1. `ajouter(route)` : si une route vers **le même réseau et le même préfixe** existe déjà, on garde celle qui a la **plus petite métrique** (la nouvelle remplace l'ancienne seulement si elle est strictement meilleure). Sinon on l'ajoute.
2. `chercher(ip)` : parmi les routes qui correspondent, renvoie celle qui a le **préfixe le plus long**, ou `None` si aucune ne correspond. `0.0.0.0/0` (route par défaut) correspond à toutes les adresses.
3. `__len__` donne le nombre de routes.
4. `__iter__` permet d'écrire `for route in table:`. Les routes sont alors parcourues du préfixe le plus long au plus court, comme dans un `show ip route` trié. La liste `routes` elle-même ne doit pas être modifiée.

```text
>>> t = TableRoutage()
>>> t.ajouter(Route("10.0.0.0/8", "10.9.9.1", "Gi0/0"))
>>> t.ajouter(Route("10.1.0.0/16", "10.9.9.2", "Gi0/0"))
>>> t.ajouter(Route("10.1.2.0/24", "10.9.9.3", "Gi0/0"))
>>> t.ajouter(Route("0.0.0.0/0", "10.9.9.4", "Gi0/0"))
>>> print(t.chercher("10.1.2.3").passerelle)
10.9.9.3
>>> print(t.chercher("10.1.9.9").passerelle)
10.9.9.2
>>> print(t.chercher("10.200.0.1").passerelle)
10.9.9.1
>>> print(t.chercher("11.0.0.1").passerelle)
10.9.9.4
>>> t.ajouter(Route("10.1.0.0/16", "10.9.9.5", "Gi0/1", 5))   # moins bonne : ignorée
>>> t.ajouter(Route("10.1.0.0/16", "10.9.9.6", "Gi0/2", 0))   # meilleure : remplace
>>> len(t)
4
>>> for r in t:
...     print(r)
10.1.2.0/24 via 10.9.9.3 (Gi0/0) [métrique 1]
10.1.0.0/16 via 10.9.9.6 (Gi0/2) [métrique 0]
10.0.0.0/8 via 10.9.9.1 (Gi0/0) [métrique 1]
0.0.0.0/0 via 10.9.9.4 (Gi0/0) [métrique 1]
```

### Partie 4 — Faire circuler un paquet

1. Créez les exceptions `AucuneRoute` et `TTLExpire` (héritent de `Exception`), et la classe `Paquet(src, dst, ttl=64)`.
2. `Routeur(nom, ips)` : `ips` est la liste des adresses de ses interfaces. Il crée sa propre `TableRoutage` vide.
3. `transmettre(paquet)` cherche la route vers `paquet.dst`.
    - Aucune route : `AucuneRoute` avec le message `R3 : aucune route vers 8.8.8.8`.
    - Route `"direct"` : le paquet est livré, on renvoie la route sans toucher au TTL.
    - Sinon, le TTL diminue de 1. S'il tombe à 0 : `TTLExpire` avec le message `TTL expiré sur R1 (paquet vers 8.8.8.8)`. Sinon, on renvoie la route.
4. Fonction `simuler(routeurs, depart, paquet)` : part du routeur `depart`, appelle `transmettre`, puis passe au routeur dont une des `ips` est la passerelle de la route. Elle s'arrête à la livraison et renvoie la **liste des noms** des routeurs traversés. Elle ne rattrape pas les exceptions.

Topologie à construire (3 routeurs en ligne) :

```text
 192.168.1.0/24          10.0.12.0/24            10.0.23.0/24          192.168.2.0/24
 [LAN 1]--Gi0/0--( R1 )--Gi0/1------Gi0/1--( R2 )--Gi0/2------Gi0/1--( R3 )--Gi0/0--[LAN 2]
                10.0.12.1           10.0.12.2   10.0.23.2         10.0.23.3
```

| Routeur | Réseau | Passerelle | Interface |
|---|---|---|---|
| R1 | 192.168.1.0/24 | direct | Gi0/0 |
| R1 | 192.168.2.0/24 | 10.0.12.2 | Gi0/1 |
| R1 | 0.0.0.0/0 | 10.0.12.2 | Gi0/1 |
| R2 | 192.168.1.0/24 | 10.0.12.1 | Gi0/1 |
| R2 | 192.168.2.0/24 | 10.0.23.3 | Gi0/2 |
| R2 | 0.0.0.0/0 | 10.0.12.1 | Gi0/1 |
| R3 | 192.168.2.0/24 | direct | Gi0/0 |

```text
>>> p = Paquet("192.168.1.10", "192.168.2.20")
>>> simuler([r1, r2, r3], r1, p)
['R1', 'R2', 'R3']
>>> p.ttl
62
>>> simuler([r1, r2, r3], r1, Paquet("192.168.1.10", "8.8.8.8", 5))
TTLExpire: TTL expiré sur R1 (paquet vers 8.8.8.8)
>>> simuler([r1, r2, r3], r3, Paquet("192.168.2.20", "8.8.8.8"))
AucuneRoute: R3 : aucune route vers 8.8.8.8
```

**Question de réflexion** : pourquoi le paquet vers 8.8.8.8 parti de R1 finit-il en `TTLExpire` au lieu d'une erreur de route ? Que faudrait-il corriger dans la configuration de R2 ? C'est exactement le rôle du TTL dans un vrai réseau.
