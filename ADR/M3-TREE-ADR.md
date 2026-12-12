---
type: STD
status: proposed
date: "2026-11-23"
intent_hash: 0xSTD_M3_TREE_ADR_KIX_20261123
repo: KIX
stratum: L2-PLATFORM
topos_node: L2-PLATFORM
---

# M3 TREE ADR — Dépôt KIX (L2-PLATFORM)

## Objectif
Indexer tous les ADR du dépôt KIX dans une structure arborescente topologique (M3 TREE) à 5 niveaux, permettant de détecter les contradictions, dépendances et conflits entre ADR avant validation.

TOPOS (L1-INFRA) est la cartographie de référence. Ce M3 TREE s'appuie sur TOPOS comme fondement topologique et ne crée pas de carte parallèle.

## Structure topologique

```
M3 TREE ADR — KIX (L2-PLATFORM)
│
├─ NIVEAU 1 — REPO : KIX
│  └─ Strate : L2-PLATFORM
│  └─ Nœud TOPOS : L2-PLATFORM / KIX
│
├─ NIVEAU 2 — STRATE : L2-PLATFORM
│  └─ Dépendance : GOVERNANCE-HUB (L0-CANON, SOT known_repositories.yaml)
│
├─ NIVEAU 3 — ÉCOSYSTÈME LOCAL (ENV2 global)
│  └─ M3-BRANCH central : GOVERNANCE-HUB
│
├─ NIVEAU 4 — MULTI ENV2-ENV3 (hybride ENV2 ↔ ENV3)
│  └─ Aucun ADR transverse identifié à ce stade
│
└─ NIVEAU 5 — MULTI-ENV (ENV6 et autres ENV)
   └─ Aucun ADR transverse identifié à ce stade

## Index des ADR (niveau 1 — dépôt KIX)

| ID | Fichier | Titre | Statut | Date | IntentHash | Dépendances | Conflits |
|----|---------|-------|--------|------|------------|-------------|----------|
| ADR-KIX-WINDOW-POLICY-20260928 | ADR-KIX-WINDOW-POLICY-20260928.md | KIX Window Policy | À auditer | À auditer | À auditer | À auditer | Aucun |

## Règles de cohérence (gardiens CHECK / G-PROOF)

1. **Fibrosité** : tout ADR doit être rattaché à un nœud TOPOS. KIX est indexé sous L2-PLATFORM.
2. **Pas de doublon d'intent_hash** : avant création d'un nouvel ADR dans KIX, vérifier qu'aucun ADR des autres dépôts ne couvre le même intent_hash.
3. **Statut de propagation** : un ADR `accepted` dans GOVERNANCE-HUB (niveau 3) s'impose à KIX (niveau 1, strate L2-PLATFORM) en cas de conflit.
4. **Vérification pré-commit** : tout nouveau ADR dans KIX doit être indexé dans ce M3 TREE avant commit.

## Statut
proposed — en attente de validation HITL architecte

## Référence
- **STD** : STD-M3-TREE-ADR-REPO (REPO-STANDARDS/standards/, accepté `d03f735`)
- **ADR** : ADR-M3-TREE-ADR-COHERENCE (GOVERNANCE-HUB/ADR/, accepté `f6e71055`)
- **Dépôt** : KIX (L2-PLATFORM) / ADR/
- **IntentHash** : 0xSTD_M3_TREE_ADR_KIX_20261123
