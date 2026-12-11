# Fyscalys SFE — Retours marchandise (comercom_addons) pour Odoo

Module de liaison entre [fyscalys-sfe](https://github.com/Masshen/fyscalys-sfe) et le
module client `comercom_addons` (workflow de retour marchandise : demande de retour,
bon de retour, avoir généré automatiquement).

`comercom_addons` crée un avoir dès qu'un bon de retour est validé, sans jamais
renseigner la facture d'origine ni la nature DGI de l'avoir (COR, RAN, RAM, RRR) — des
informations propres à Fyscalys SFE que `comercom_addons` ne connaît pas, et qu'il ne
doit pas avoir à connaître. Ce module ne modifie **aucun fichier** de `comercom_addons`.
Juste avant la validation de l'avoir, il retrouve la facture d'origine (via la commande
de vente liée au retour) et, si elle est normalisée auprès de la DGI, renseigne
automatiquement la facture d'origine et la nature **RAN** (annulation), choisie par
défaut pour un retour de marchandise — l'utilisateur garde la main pour la changer (les
4 natures restent disponibles) en remettant l'avoir en brouillon. Si l'origine n'est pas
trouvée ou pas normalisée, rien n'est rempli : l'avoir reste à compléter à la main, ou
hors circuit DGI si la facture d'origine n'a jamais été envoyée — exactement comme un
avoir créé par toute autre voie.

**Installé automatiquement** avec `fyscalys_sfe` dès que `comercom_addons` est présent —
pas d'installation séparée à faire en général. Publié dans son propre dépôt pour que son
code source reste indépendant et facile à auditer, comme les autres modules de liaison
Fyscalys SFE.

## Branches

| Branche | Odoo |
|---|---|
| `18.0` (par défaut) | Odoo 18 |

## Installation

```bash
git clone --branch 18.0 https://github.com/Masshen/fyscalys-sfe-comercom.git fyscalys_sfe_comercom
```

Déposez le dossier dans le même chemin d'extensions que
[fyscalys-sfe](https://github.com/Masshen/fyscalys-sfe) (prérequis) et que `comercom_addons`.

## Licence

[OPL-1](https://www.odoo.com/documentation/user/18.0/legal/licenses.html) (Odoo
Proprietary License v1.0) — voir [`LICENSE`](LICENSE).
