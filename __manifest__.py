{
    "name": "Fyscalys SFE – Retours marchandise (comercom_addons)",
    "version": "18.0.1.1.2",
    "summary": "Complète automatiquement un avoir DGI créé par le flux de retour marchandise de comercom_addons",
    "description": """
Liaison entre Fyscalys SFE et comercom_addons
==============================================

comercom_addons crée automatiquement un avoir (« Demande de retour » → bon de
retour validé) sans jamais renseigner la facture d'origine ni la nature DGI de
l'avoir (COR, RAN, RAM, RRR) — des informations propres à Fyscalys SFE que
comercom_addons ne connaît pas, et qu'il ne doit pas avoir à connaître.

Ce module ne modifie aucun fichier de comercom_addons. Il se contente, juste
avant la validation de l'avoir, de retrouver la facture d'origine (via la
commande de vente liée au retour) et, si elle est normalisée auprès de la DGI,
de renseigner automatiquement :

- la **facture d'origine** (reprise de la commande de vente du retour) ;
- la **nature DGI « RAN » (annulation)**, choisie par défaut pour un retour de
  marchandise ; l'utilisateur garde la main pour la changer (les 4 natures
  restent disponibles) en remettant l'avoir en brouillon.

Si l'origine n'est pas trouvée ou pas normalisée, rien n'est rempli : l'avoir
reste à compléter à la main (ou hors circuit DGI si la facture d'origine n'a
jamais été envoyée), exactement comme un avoir créé par toute autre voie.
""",
    "category": "Accounting/Localizations/EDI",
    "author": "Fyscalys",
    "website": "https://github.com/Masshen/fyscalys-sfe-comercom",
    "license": "OPL-1",
    "development_status": "Production/Stable",
    "depends": ["fyscalys_sfe", "comercom_addons"],
    "auto_install": True,
    "images": ["static/description/icon.png"],
    "installable": True,
}
