"""
R3.08 — Entraînement — Exercice A : Formes géométriques (polymorphisme)
Partie 1 : la classe mère Forme (validée)
"""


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
