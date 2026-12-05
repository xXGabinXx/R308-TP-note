"""
R3.08 — Entraînement TP noté — Sujet 1 : Bibliothèque
Partie 1 : la classe Livre (validée)
"""


class Livre:
    """Un livre de la médiathèque : titre, auteur, année de publication
    et nombre d'emprunts (en lecture seule)."""

    def __init__(self, titre: str, auteur: str, annee: int) -> None:
        # --- Q3 : vérification des types ------------------------------------
        # On vérifie AVANT de créer les attributs : si un argument est
        # mauvais, l'objet n'est jamais construit.
        if not isinstance(titre, str):
            raise TypeError(f"On attend un nom de titre et pas un "
                            f"{type(titre).__name__}")

        if not isinstance(auteur, str):
            raise TypeError(f"On attend un nom d'auteur et pas un "
                            f"{type(auteur).__name__}")

        # bool hérite de int : isinstance(True, int) vaut True.
        # Le « or isinstance(annee, bool) » refuse donc aussi True / False.
        if not isinstance(annee, int) or isinstance(annee, bool):
            raise TypeError(f"On attend un entier et pas un "
                            f"{type(annee).__name__}")

        # --- Q3 : vérification de la valeur ---------------------------------
        # Fait APRÈS le test de type : on sait déjà que annee est un int,
        # donc la comparaison avec < et > ne peut pas planter.
        # « strictement » négative / supérieure : 0 et 2026 sont acceptés.
        if annee < 0 or annee > 2026:
            raise ValueError(f"année invalide : {annee} "
                             f"(doit être entre 0 et 2026)")

        # --- Q1 : attributs publics -----------------------------------------
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        # --- Q4 : attribut « privé » ----------------------------------------
        # Ce n'est pas un argument du constructeur : tout livre commence
        # à 0 emprunt. Le _ indique « ne pas modifier depuis l'extérieur ».
        self._nb_emprunts: int = 0

    # --- Q4 : getter sans setter -> lecture seule ---------------------------
    # livre.nb_emprunts appelle cette méthode ;
    # livre.nb_emprunts = 5 lève AttributeError (pas de setter).
    @property
    def nb_emprunts(self) -> int:
        return self._nb_emprunts

    # --- Q2 : affichage -----------------------------------------------------
    # Format imposé à la lettre. On passe par le getter (self.nb_emprunts)
    # plutôt que par l'attribut privé.
    def __str__(self) -> str:
        return (f"« {self.titre} » de {self.auteur} ({self.annee}), "
                f"emprunté {self.nb_emprunts} fois")

    # --- Q5 : emprunt -------------------------------------------------------
    # Pas de return -> annotation None.
    # Seul endroit où le nombre d'emprunts change : on modifie l'attribut
    # privé depuis l'intérieur de la classe, ce qui est autorisé.
    def emprunter(self) -> None:
        print(f"Bonne lecture avec « {self.titre} » !")
        self._nb_emprunts += 1


if __name__ == "__main__":
    l1 = Livre("Germinal", "Zola", 1885)
    print(l1)
    l1.emprunter()
    print(l1)
    print(l1.nb_emprunts)
    try:
        l1.nb_emprunts = 500
    except AttributeError:
        print("OK : nb_emprunts est en lecture seule")
