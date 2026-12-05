import json


class Artisan:
    def __init__(self, nom: str, specialite: str, experience: int) -> None:
        if not isinstance(nom, str):
            raise TypeError(f"le nom doit être une chaîne de caractères, "
                            f"pas {type(nom).__name__}")
        if not isinstance(specialite, str):
            raise TypeError(f"la spécialité doit être une chaîne de caractères, "
                            f"pas {type(specialite).__name__}")
        if type(experience) is not int:
            raise TypeError(f"l'expérience doit être un entier, "
                            f"pas {type(experience).__name__}")
        if experience < 0:
            raise ValueError(f"l'expérience ne peut pas être négative "
                             f"(reçu : {experience})")
        self.nom = nom
        self.specialite = specialite
        self._experience = experience

    @property
    def experience(self) -> int:
        return self._experience

    def __str__(self) -> str:
        return (f"{self.nom}, spécialité {self.specialite}, "
                f"{self.experience} an(s) d'expérience")

    def anniversaire(self) -> None:
        print(f"Joyeux anniversaire {self.nom} !")
        self._experience += 1

    def vers_dict(self) -> dict:
        return {"nom": self.nom,
                "specialite": self.specialite,
                "experience": self.experience}

    def sauvegarde(self, nom_fichier: str) -> None:
        with open(nom_fichier, "w", encoding="utf-8") as f:
            json.dump(self.vers_dict(), f, ensure_ascii=False)


def restauration_artisan(nom_fichier: str) -> Artisan:
    with open(nom_fichier, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    return Artisan(donnees["nom"], donnees["specialite"], donnees["experience"])


class Ouvrage:
    def __init__(self, nom: str) -> None:
        self.nom: str = nom
        self.artisans: list[Artisan] = []
        self.besoins: dict[str, int] = {}

    def ajouter_artisan(self, artisan: Artisan) -> None:
        self.artisans.append(artisan)

    def nb_par_spe(self, spe: str) -> int:
        compteur = 0
        for artisan in self.artisans:
            if artisan.specialite == spe:
                compteur += 1
        return compteur

    def ajouter_besoin(self, spe: str, nb: int) -> None:
        self.besoins[spe] = nb

    def verif_besoins(self) -> bool:
        for spe, nb in self.besoins.items():
            if self.nb_par_spe(spe) < nb:
                return False
        return True

    def vers_dict(self) -> dict:
        return {"nom": self.nom,
                "besoins": self.besoins,
                "artisans": [a.vers_dict() for a in self.artisans]}

    def sauvegarde(self, nom_fichier: str) -> None:
        with open(nom_fichier, "w", encoding="utf-8") as f:
            json.dump(self.vers_dict(), f, ensure_ascii=False)


class OuvrageExceptionnel(Ouvrage):
    def __init__(self, nom: str, niveau: int) -> None:
        super().__init__(nom)
        self.niveau: int = niveau

    def ajouter_artisan(self, artisan: Artisan) -> None:
        if artisan.experience < self.niveau:
            raise ValueError(f"{artisan} n'a pas le niveau pour cet ouvrage")
        super().ajouter_artisan(artisan)

    def vers_dict(self) -> dict:
        donnees = super().vers_dict()
        donnees["niveau"] = self.niveau
        return donnees


def restauration_ouvrage(nom_fichier: str) -> Ouvrage:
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
    with open(nom_fichier, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    ouvrage = OuvrageExceptionnel(donnees["nom"], donnees["niveau"])
    for spe, nb in donnees["besoins"].items():
        ouvrage.ajouter_besoin(spe, nb)
    for a in donnees["artisans"]:
        ouvrage.ajouter_artisan(Artisan(a["nom"], a["specialite"],
                                        a["experience"]))
    return ouvrage


if __name__ == "__main__":
    jos = Artisan("Josiane", "menuiserie", 19)
    print(jos)
    print(jos.experience)
    try:
        jos.experience = 25
    except AttributeError:
        print("OK : experience est en lecture seule")
    jos.anniversaire()
    print(jos)

    chantier = Ouvrage("Chantier salle 3140")
    chantier.ajouter_artisan(Artisan("Ève", "placo", 2))
    chantier.ajouter_artisan(Artisan("John", "élec", 14))
    chantier.ajouter_artisan(Artisan("Camille", "placo", 25))
    print(chantier.nb_par_spe("placo"), chantier.nb_par_spe("élec"),
          chantier.nb_par_spe("menuiserie"))
    chantier.ajouter_besoin("placo", 2)
    print(chantier.verif_besoins())
    chantier.ajouter_besoin("peinture", 1)
    print(chantier.verif_besoins())

    ouv = OuvrageExceptionnel("Restauration château", 10)
    ouv.ajouter_artisan(Artisan("Josiane", "élec", 17))
    try:
        ouv.ajouter_artisan(Artisan("Lulu", "placo", 4))
    except ValueError as e:
        print("ValueError :", e)

    jos.sauvegarde("artisan.json")
    print(restauration_artisan("artisan.json"))
