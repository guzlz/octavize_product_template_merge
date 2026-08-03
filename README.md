# Octavize - Product Template Merge

Module Odoo 19 (Community) ajoutant un wizard de fusion de fiches
produits (`product.template`), accessible depuis le menu contextuel
"Actions" des vues liste/formulaire produit.

## Pourquoi ce module

Sur un catalogue produit alimenté par plusieurs personnes ou par des
imports successifs (migration, connecteur e-commerce, saisie
manuelle), il est fréquent de se retrouver avec plusieurs fiches
produit en double pour le même article — chacune avec sa propre
nomenclature (BOM), ce qui fragmente les données de fabrication et
complique le suivi des coûts. Odoo n'a pas d'outil natif pour fusionner
des fiches produit comme il en existe un pour les contacts.

Ce module comble ce manque côté nomenclatures : il permet de fusionner
des doublons de produits en réaffectant proprement leurs
nomenclatures MRP vers une fiche produit unique, plutôt que de devoir
le faire à la main enregistrement par enregistrement — utile en sortie
de dédoublonnage catalogue ou après une migration de données produit.

## Aperçu

_Captures d'écran à venir._

## Ce que fait le module

`product.template` reçoit un champ `merged_into_id` (traçabilité pure,
non affiché dans les vues) pointant, pour un produit archivé, vers le
produit de destination de sa fusion. Le wizard
`product.template.merge.wizard` propose les produits sources
(pré-remplis depuis la sélection) et un produit de destination
(contraint à faire partie des sources). `action_merge()` : recherche
toutes les nomenclatures (`mrp.bom`) liées aux produits sources (par
template ou par variante), les réaffecte au produit de destination
(en effaçant le lien variante-spécifique si la variante n'appartient
pas au template de destination), puis archive les produits sources
(`active = False`) et renseigne `merged_into_id`.

## Impact sur l'instance

**Seules les nomenclatures MRP sont transférées** — aucune autre
donnée liée (ventes, achats, mouvements de stock, factures) n'est
fusionnée ou redirigée. Les produits sources sont archivés (pas
supprimés) à l'issue de la fusion — opération jugée sensible en
pratique, sans fonction d'annulation.

## Plateforme et prérequis d'installation

- Odoo 19.0, modules Community `product` et `mrp` (obligatoire : toute
  la logique de transfert repose sur `mrp.bom`).
- Le wizard est accessible à tout le groupe `base.group_user`
  (utilisateur interne standard) — aucune restriction à un groupe
  métier spécifique.

## Limites connues

- **Fusion partielle** : ce n'est pas une fusion complète au sens de
  l'outil natif de fusion de contacts Odoo. Toutes les relations autres
  que les nomenclatures (commandes de vente/achat passées, mouvements
  de stock, factures, historique) continuent de pointer vers les
  produits archivés.
- Les produits sources restent visibles avec le filtre "Archivé" et
  peuvent apparaître comme références inactives ailleurs dans Odoo.
- Aucune exploitation UI du champ `merged_into_id` (pas de smart
  button ni de redirection automatique vers la destination).
- Aucune vérification de compatibilité entre produits fusionnés (même
  catégorie, unité de mesure, attributs) avant la fusion des BOM.
- Ouvert à tout utilisateur interne standard — à restreindre par
  groupe si besoin en production.

## Réutilisation

Le pattern (wizard de fusion avec réaffectation ciblée + archivage) est
un point de départ générique pour toute fusion de référentiel Odoo,
mais nécessite d'être étendu pour couvrir vos propres modèles liés
avant un usage en production au-delà des nomenclatures.

## Licence

LGPL-3 — voir [LICENSE](LICENSE).
