"""
R3.08 — Entraînement — Exercice A : Formes géométriques (polymorphisme)
Partie 1 : la classe mère Forme (validée)
Partie 2 : Cercle et Rectangle (validée)
Partie 3 : Carre et Triangle (validée)
"""

# Imports en haut du fichier : pi pour le cercle, sqrt pour Héron.
from math import pi, sqrt


class Forme:
    """Classe mère de toutes les formes. Elle ne sait pas calculer son aire
    ni son périmètre : ce sont les classes filles qui le feront. En revanche
    elle sait s'afficher et se comparer, pour TOUTES les formes à la fois."""

    def __init__(self, nom: str) -> None:
        # Seul attribut commun à toutes les formes : leur nom
        # ("Cercle", "Rectangle"...). Les dimensions sont propres
        # à chaque classe fille.
        self.nom = nom

    # --- Méthodes « à redéfinir » -------------------------------------------
    # Une Forme « tout court » ne peut pas se calculer. Lever
    # NotImplementedError oblige chaque classe fille à redéfinir ces
    # méthodes : si on oublie, l'erreur est claire au lieu d'un résultat faux.
    def aire(self) -> float:
        raise NotImplementedError("aire() doit être définie dans la classe fille")

    def perimetre(self) -> float:
        raise NotImplementedError("perimetre() doit être définie dans la "
                                  "classe fille")

    # --- Affichage commun (polymorphisme) -----------------------------------
    # Écrit UNE SEULE FOIS ici. self.aire() appelle la version de l'objet
    # réel (Cercle, Rectangle...), donc ce __str__ marche pour toutes les
    # classes filles sans être recopié.
    # :.2f force l'affichage de 2 décimales (12.0 -> "12.00"), ce que
    # round(x, 2) ne fait pas.
    def __str__(self) -> str:
        return (f"{self.nom} : aire = {self.aire():.2f}, "
                f"périmètre = {self.perimetre():.2f}")

    # --- Comparaison ---------------------------------------------------------
    # forme1 < forme2 appelle forme1.__lt__(forme2).
    # Le type est entre guillemets : pendant la lecture du corps de la
    # classe, le nom Forme n'existe pas encore (NameError avant Python 3.14).
    # Grâce à __lt__, sorted(), max() et min() marchent sur une liste de formes.
    def __lt__(self, forme: "Forme") -> bool:
        return self.aire() < forme.aire()

    # --- Vérification partagée ----------------------------------------------
    # @staticmethod : pas de self, car on vérifie juste une valeur, sans
    # avoir besoin d'un objet. Rangée dans Forme car toutes les classes
    # filles en auront besoin pour leurs dimensions (rayon, côtés...).
    @staticmethod
    def _verifier_dimension(valeur: float) -> None:
        # (int, float) : un tuple de types = « int OU float ».
        # bool hérite de int, on l'exclut donc explicitement.
        if not isinstance(valeur, (int, float)) or isinstance(valeur, bool):
            raise TypeError(f"On attend un int ou float, pas "
                            f"{type(valeur).__name__}")
        # Strictement positive : 0 est refusé.
        if valeur <= 0:
            raise ValueError(f"la dimension doit être strictement positive "
                             f"(reçu : {valeur})")


# =============================================================================
# Partie 2 — Cercle et Rectangle
# =============================================================================

class Cercle(Forme):
    """Un cercle, défini par son rayon. Hérite de Forme : il récupère
    __str__, __lt__ et _verifier_dimension sans les réécrire."""

    def __init__(self, rayon: float) -> None:
        # 1) Constructeur parent : crée self.nom. Le nom est toujours
        #    "Cercle", donc il est écrit ici et pas passé en paramètre.
        #    super() avec parenthèses = « le parent de cet objet ».
        super().__init__("Cercle")
        # 2) Vérification AVANT de stocker : Cercle(-3) est refusé
        #    dès la création, l'objet invalide n'existe jamais.
        Cercle._verifier_dimension(rayon)
        # 3) Stockage de la dimension propre au cercle.
        self.rayon = rayon

    # Redéfinition des méthodes « à remplir » de Forme : uniquement
    # le calcul, la vérification a déjà été faite dans __init__.
    def aire(self) -> float:
        return pi * self.rayon ** 2

    def perimetre(self) -> float:
        return 2 * pi * self.rayon


class Rectangle(Forme):
    """Un rectangle, défini par sa largeur et sa hauteur."""

    def __init__(self, largeur: float, hauteur: float) -> None:
        super().__init__("Rectangle")
        # Deux dimensions -> deux vérifications, une seule fois chacune.
        Rectangle._verifier_dimension(hauteur)
        Rectangle._verifier_dimension(largeur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self) -> float:
        return self.hauteur * self.largeur

    def perimetre(self) -> float:
        return (self.hauteur + self.largeur) * 2


# =============================================================================
# Partie 3 — Carre et Triangle
# =============================================================================

class Carre(Rectangle):
    """Un carré est un rectangle dont les deux côtés sont égaux.
    Il hérite de Rectangle (pas de Forme) : aire(), perimetre() et la
    vérification des dimensions sont réutilisées sans être réécrites."""

    def __init__(self, cote: float) -> None:
        # Le constructeur de Rectangle vérifie et stocke largeur = hauteur
        # = cote... mais il fixe aussi self.nom = "Rectangle".
        super().__init__(cote, cote)
        # self.nom est un attribut normal : on le remplace APRÈS l'appel
        # au parent pour que le carré s'affiche « Carré ».
        self.nom = "Carré"


class Triangle(Forme):
    """Un triangle défini par ses trois côtés a, b et c."""

    def __init__(self, a: float, b: float, c: float) -> None:
        super().__init__("Triangle")
        # 1) D'abord le type et le signe de chaque côté...
        Triangle._verifier_dimension(a)
        Triangle._verifier_dimension(b)
        Triangle._verifier_dimension(c)
        # 2) ...ensuite seulement l'inégalité triangulaire : un côté doit
        #    être strictement plus petit que la somme des deux autres.
        #    (Dans l'autre ordre, Triangle("3", 4, 5) planterait sur la
        #    comparaison avec une erreur incompréhensible.)
        if a >= b + c or b >= a + c or c >= b + a:
            raise ValueError(f"les côtés {a}, {b}, {c} "
                             f"ne forment pas un triangle")
        self.a = a
        self.b = b
        self.c = c

    def aire(self) -> float:
        # Formule de Héron. p = demi-périmètre : on réutilise perimetre()
        # (avec les parenthèses, sinon on divise la méthode elle-même).
        p = self.perimetre() / 2
        return sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def perimetre(self) -> float:
        return self.a + self.b + self.c


if __name__ == "__main__":
    # Partie 1 seule : on ne peut pas encore créer de formes concrètes,
    # on teste donc les erreurs attendues.
    for valeur in (3, 2.5, -1, 0, True, "4"):
        try:
            Forme._verifier_dimension(valeur)
            print(f"{valeur!r} : OK")
        except (TypeError, ValueError) as e:
            print(f"{valeur!r} : {type(e).__name__} : {e}")

    try:
        Forme("test").aire()
    except NotImplementedError as e:
        print("NotImplementedError :", e)

    # Test 3 (partie 2) : __str__ de Forme marche pour les classes filles
    print(Cercle(5))
    print(Rectangle(4, 3))
    try:
        Rectangle(4, -1)
    except ValueError as e:
        print("ValueError:", e)

    # Test 4 (partie 3)
    print(Carre(2))
    print(Triangle(3, 4, 5))
    try:
        Triangle(1, 2, 10)
    except ValueError as e:
        print("ValueError:", e)
    print(isinstance(Carre(2), Rectangle))   # True : un carré EST un rectangle
