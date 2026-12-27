# TECHNICAL REPORT — Harmonisation catalogue Label Generator

## Architecture

### Avant (v0.1.121)

```
catalog.py
  CATALOGS (dict statique)
    → get_catalog(bone_type, region) → liste fixe
```

Problème : IDs hardcodés ne correspondent pas aux IDs canoniques de Label Generator / bone-metrics.

### Après (v0.1.121+harmonisation)

```
Label Generator API                        Static CATALOGS
  GET /labels/api/accepted-labels/{bt}       (fallback)
            │                                    │
            ▼                                    │
     _fetch_lg_landmarks()                       │
     Cache TTL 300s                              │
            │                                    │
            ▼                                    ▼
       get_catalog(bone_type, region)
       ┌─────────────┴──────────────┐
       │ LG accessible              │ LG unreachable
       │ Merge LG + local           │ Fallback CATALOGS
       │ enrichment                 │ (identique avant)
       ▼                           ▼
  Catalog fusionné:
  1. LG landmarks (source: "label-generator")
     + local color/type/visibility
  2. Local-only (source: "legacy")
     + canonical_id si near-miss

LEGACY_TO_CANONICAL mapping:
  resolve_canonical_id(id) → canonical
```

## Fichiers modifiés

| Fichier | Lignes modifiées | Description |
|---|---|---|
| `src/modules/landmarks/catalog.py` | +35 | LEGACY_TO_CANONICAL, resolve_canonical_id(), canonical_id annotation |
| `src/modules/landmarks/routes.py` | +4 | Import resolve_canonical_id, resolved_ids dans formula-status |
| `src/modules/landmarks/tests/test_landmarks.py` | +55 | 6 tests croisés mapping/couverture |
| `static/landmarks.html` | +3 | Source badge [L], tooltip canonical_id |

## Décisions techniques

1. **Merge LG + local** : Label Generator est autoritaire pour `id` et `label`. Le local enrichit avec `color`, `type`, `description`, `typical_visibility`. Motivation : ne pas perdre les métadonnées d'annotation locales.

2. **Legacy préservés** : Les IDs legacy (`greater_tuberosity`, etc.) sont conservés dans le catalog pour backward compat avec les annotations existantes. Ils sont tagués `source: "legacy"` et annotés `canonical_id`.

3. **resolve_canonical_id()** : Fonction publique permettant à tout consommateur de résoudre un legacy ID vers son canonical. Simple dict lookup, O(1).

4. **formula-status avec résolution** : L'endpoint `/api/landmarks/formula-status/{bone_type}/{region}` résout désormais les IDs legacy avant le cross-reference bone-metrics, éliminant les faux négatifs.

5. **Cache TTL 5 min** : Évite les appels HTTP répétés à Label Generator. Graceful fallback sur valeur cachée expirée si LG unreachable.

## Alternatives considérées

- **Migration destructive** (renommer legacy IDs partout) : rejetée — casserait les annotations existantes.
- **Dual catalog** (deux listes séparées) : rejetée — complexité inutile, le merge produit une vue unifiée.
- **LG-only** (supprimer CATALOGS statique) : rejetée — le fallback est nécessaire si LG est down.
