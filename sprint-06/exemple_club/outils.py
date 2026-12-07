# dans outils.py : ajoute TON action à la fin (exemple du club : compter les entraînements)
import datetime                                   # 1 · en haut, avec les autres import


def compter_entrainements(date_fin: str):         # 2 · ta fonction : UNE action, simple et sûre
    """Donne le nombre exact d'entraînements qui restent avant une date (tournoi, match). À utiliser pour toute question « combien d'entraînements » ou « combien de séances ».
    date_fin : la date, au format AAAA-MM-JJ, par exemple 2026-12-14
    """
    fin = datetime.date.fromisoformat(date_fin)
    jour, n = datetime.date.today(), 0
    while True:
        jour += datetime.timedelta(days=1)
        if jour >= fin:
            return n                              # return, pas print : c'est ce que l'IA reçoit
        if jour.weekday() in (2, 5):              # le mercredi et le samedi
            n += 1


OUTILS = [compter_entrainements]                  # 3 · la liste des outils donnés à l'IA
