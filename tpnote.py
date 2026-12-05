"""
R3.08 — Consolidation de la programmation — TP noté
Gestion du personnel et des chantiers d'une entreprise de BTP.

Classes : Artisan, Ouvrage, OuvrageExceptionnel
Fonctions : restauration_artisan (+ bonus : restauration_ouvrage,
            restauration_ouvrage_exceptionnel)
"""

import json


# =============================================================================
# 1. La classe Artisan
# =============================================================================

class Artisan:
    """Un artisan de l'entreprise : nom, spécialité et années d'expérience."""

    def __init__(self, nom: str, specialite: str, experience: int) -> None:
        # --- Q3 : vérifications AVANT de créer les attributs ---------------
        # Si on affectait d'abord, un objet invalide existerait déjà au moment
        # de lever l'exception : on vérifie donc en premier.
        if not isinstance(nom, str):
            raise TypeError(f"le nom doit être une chaîne de caractères, "
                            f"pas {type(nom).__name__}")
        if not isinstance(specialite, str):
            raise TypeError(f"la spécialité doit être une chaîne de caractères, "
                            f"pas {type(specialite).__name__}")
        # Piège : bool hérite de int, donc isinstance(True, int) vaut True.
        # On exclut explicitement les booléens pour qu'Artisan("A", "B", True)
        # soit refusé.
        if isinstance(experience, bool) or not isinstance(experience, int):
            raise TypeError(f"l'expérience doit être un entier, "
                            f"pas {type(experience).__name__}")
        if experience < 0:  # « strictement négatif » : 0 est autorisé
            raise ValueError(f"l'expérience ne peut pas être négative "
                             f"(reçu : {experience})")

        # --- Q1 : attributs publics ----------------------------------------
        self.nom = nom
        self.specialite = specialite
        # --- Q4 : attribut « privé » à la façon Python ---------------------
        # Le préfixe _ signale « ne pas toucher depuis l'extérieur ».
        # On écrit directement dans _experience car la propriété n'a pas
        # de setter (self.experience = ... lèverait AttributeError).
        self._experience = experience

    # --- Q4 : getter sans setter -> lecture seule ---------------------------
    @property
    def experience(self) -> int:
        """Nombre d'années d'expérience (lecture seule depuis l'extérieur)."""
        return self._experience

    # --- Q2 : affichage -----------------------------------------------------
    def __str__(self) -> str:
        # Format exigé à la lettre par le sujet.
        return (f"{self.nom}, spécialité {self.specialite}, "
                f"{self.experience} an(s) d'expérience")

    # --- Q5 : anniversaire --------------------------------------------------
    def anniversaire(self) -> None:
        """Affiche un message et ajoute 1 an d'expérience."""
        print(f"Joyeux anniversaire {self.nom} !")
        # Pas de setter : on modifie l'attribut privé depuis l'intérieur
        # de la classe, ce qui est autorisé.
        self._experience += 1

    # --- 4.1 : sérialisation ------------------------------------------------
    def vers_dict(self) -> dict:
        """Méthode d'aide : renvoie les données de l'artisan sous forme de
        dictionnaire, avec les clés imposées par le sujet ("experience" et
        non "_experience"). Réutilisée par la sauvegarde des ouvrages."""
        return {"nom": self.nom,
                "specialite": self.specialite,
                "experience": self.experience}

    def sauvegarde(self, nom_fichier: str) -> None:
        """Sauvegarde l'artisan au format JSON :
        {"nom": ..., "specialite": ..., "experience": ...}"""
        # On ne fait PAS json.dump(self.__dict__) : la clé serait
        # "_experience" et ne respecterait pas le format demandé.
        # ensure_ascii=False garde les accents lisibles (« Ève », « élec »).
        with open(nom_fichier, "w", encoding="utf-8") as f:
            json.dump(self.vers_dict(), f, ensure_ascii=False)


# --- 4.2 : restauration (fonction, pas méthode) -----------------------------
def restauration_artisan(nom_fichier: str) -> Artisan:
    """Lit un fichier JSON au format de Artisan.sauvegarde et reconstruit
    l'objet Artisan correspondant."""
    with open(nom_fichier, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    # Passer par le constructeur relance les vérifications de type.
    return Artisan(donnees["nom"], donnees["specialite"], donnees["experience"])


# =============================================================================
# 2. La classe Ouvrage
# =============================================================================

class Ouvrage:
    """Un chantier : nom, artisans affectés et besoins par spécialité."""

    def __init__(self, nom: str) -> None:
        # Q1 : pas de vérification de type demandée ici.
        self.nom: str = nom
        # Liste des artisans affectés au chantier (vide au départ).
        self.artisans: list[Artisan] = []
        # Besoins : spécialité -> nombre minimum d'artisans requis.
        self.besoins: dict[str, int] = {}

    # --- Q2 -----------------------------------------------------------------
    def ajouter_artisan(self, artisan: Artisan) -> None:
        """Affecte un artisan au chantier."""
        self.artisans.append(artisan)

    # --- Q3 -----------------------------------------------------------------
    def nb_par_spe(self, spe: str) -> int:
        """Compte les artisans du chantier qui ont la spécialité spe."""
        compteur = 0
        for artisan in self.artisans:
            if artisan.specialite == spe:
                compteur += 1
        return compteur

    # --- Q4 -----------------------------------------------------------------
    def ajouter_besoin(self, spe: str, nb: int) -> None:
        """Associe nb à la spécialité spe. Si un besoin existe déjà pour
        cette spécialité, l'affectation dans le dict le remplace."""
        self.besoins[spe] = nb

    # --- Q5 -----------------------------------------------------------------
    def verif_besoins(self) -> bool:
        """True si chaque besoin est couvert (au moins nb artisans de la
        spécialité), False sinon."""
        for spe, nb in self.besoins.items():
            # « au minimum nb » : il manque quelqu'un seulement si on a
            # STRICTEMENT moins que nb (avoir exactement nb suffit).
            if self.nb_par_spe(spe) < nb:
                return False  # un seul besoin non couvert suffit
        return True  # aucun besoin manquant (vrai aussi si besoins est vide)

    # --- 4.3 (bonus) --------------------------------------------------------
    def vers_dict(self) -> dict:
        """Données de l'ouvrage sous forme de dictionnaire. Les artisans
        sont convertis un par un grâce à Artisan.vers_dict."""
        return {"nom": self.nom,
                "besoins": self.besoins,
                "artisans": [a.vers_dict() for a in self.artisans]}

    def sauvegarde(self, nom_fichier: str) -> None:
        """Sauvegarde l'ouvrage (et ses artisans) au format JSON."""
        # self.vers_dict() appelle la version de la classe réelle de l'objet :
        # pour un OuvrageExceptionnel, le niveau sera donc inclus
        # sans réécrire cette méthode.
        with open(nom_fichier, "w", encoding="utf-8") as f:
            json.dump(self.vers_dict(), f, ensure_ascii=False)


# =============================================================================
# 3. La classe OuvrageExceptionnel
# =============================================================================

class OuvrageExceptionnel(Ouvrage):
    """Ouvrage n'acceptant que des artisans assez expérimentés."""

    def __init__(self, nom: str, niveau: int) -> None:
        # Q1 : le constructeur parent crée nom, artisans et besoins.
        super().__init__(nom)
        # Expérience minimale requise (en années).
        self.niveau: int = niveau

    # --- Q2 : redéfinition --------------------------------------------------
    def ajouter_artisan(self, artisan: Artisan) -> None:
        """Ajoute l'artisan seulement si son expérience >= niveau,
        sinon lève une ValueError."""
        if artisan.experience < self.niveau:
            # Message identique à celui du traceback du sujet.
            raise ValueError(f"{artisan} n'a pas le niveau pour cet ouvrage")
        # On réutilise la méthode du parent au lieu de refaire l'append.
        super().ajouter_artisan(artisan)

    # --- 4.3 (bonus) --------------------------------------------------------
    def vers_dict(self) -> dict:
        """Comme Ouvrage.vers_dict, avec en plus le niveau."""
        donnees = super().vers_dict()
        donnees["niveau"] = self.niveau
        return donnees


# --- 4.3 (bonus) : restauration des ouvrages --------------------------------
def restauration_ouvrage(nom_fichier: str) -> Ouvrage:
    """Reconstruit un Ouvrage à partir d'un fichier JSON créé par
    Ouvrage.sauvegarde."""
    with open(nom_fichier, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    ouvrage = Ouvrage(donnees["nom"])
    for spe, nb in donnees["besoins"].items():
        ouvrage.ajouter_besoin(spe, nb)
    for a in donnees["artisans"]:
        ouvrage.ajouter_artisan(Artisan(a["nom"], a["specialite"],
                                        a["experience"]))
    return ouvrage


def restauration_ouvrage_exceptionnel(nom_fichier: str) -> OuvrageExceptionnel:
    """Reconstruit un OuvrageExceptionnel à partir d'un fichier JSON créé
    par OuvrageExceptionnel.sauvegarde."""
    with open(nom_fichier, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    ouvrage = OuvrageExceptionnel(donnees["nom"], donnees["niveau"])
    for spe, nb in donnees["besoins"].items():
        ouvrage.ajouter_besoin(spe, nb)
    for a in donnees["artisans"]:
        # Passe par la méthode redéfinie : le niveau est revérifié.
        ouvrage.ajouter_artisan(Artisan(a["nom"], a["specialite"],
                                        a["experience"]))
    return ouvrage


# =============================================================================
# Tests rapides (exemples du sujet)
# =============================================================================

if __name__ == "__main__":
    # Partie 1
    jos = Artisan("Josiane", "menuiserie", 19)
    print(jos)
    jos.anniversaire()
    print(jos)

    # Partie 2
    chantier = Ouvrage("Chantier salle 3140")
    chantier.ajouter_artisan(Artisan("Ève", "placo", 2))
    chantier.ajouter_artisan(Artisan("John", "élec", 14))
    chantier.ajouter_artisan(Artisan("Camille", "placo", 25))
    print(chantier.nb_par_spe("placo"), chantier.nb_par_spe("élec"),
          chantier.nb_par_spe("menuiserie"))  # 2 1 0
    chantier.ajouter_besoin("placo", 2)
    print(chantier.verif_besoins())  # True
    chantier.ajouter_besoin("peinture", 1)
    print(chantier.verif_besoins())  # False

    # Partie 3
    ouv = OuvrageExceptionnel("Restauration château", 10)
    ouv.ajouter_artisan(Artisan("Josiane", "élec", 17))
    try:
        ouv.ajouter_artisan(Artisan("Lulu", "placo", 4))
    except ValueError as e:
        print("ValueError :", e)

    # Partie 4
    jos.sauvegarde("artisan.json")
    print(restauration_artisan("artisan.json"))
