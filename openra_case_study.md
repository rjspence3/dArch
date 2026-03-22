# Case Study: OpenRA/OpenRA
## Constraint Extraction Analysis

**Target Repository:** `OpenRA/OpenRA`
**Analysis Date:** 2025-11-25

---

### Executive Summary

The following decisions define the core architectural constraints of OpenRA. We extract these by requiring explicit evidence of L2/L3 conditions (networking, serialization, lifecycle invariants, etc.) rather than simple keyword matching.

> [!NOTE]
> Most repositories yield 0–3 irreversible constraints per year; this is expected and desirable.

---

### Technical Risks to Watch
> **Risk: False negatives due to under-articulated rationale**
> This system favors explicit engineering cultures. High-signal teams often assume shared knowledge ("this breaks determinism" with no elaboration), which may lead to false negatives in automated extraction. This is a known acceptance bias for this architectural artifact.

---

### Extracted Constraints (Validated)

### 🛑 Try to avoid ordering dead actors in AI squads
**Type:** Anti-Decision
**Date:** 2025-11-06
**Subsystem:** Simulation
**Constraint:** *Actor validity enforcement*
**Prevents:** Reversing this would allow dead actors to be included in squad orders, leading to potential crashes or logic errors in AI behavior that assumes all actors are valid.

[View PR](https://github.com/OpenRA/OpenRA/pull/22146)

---

### 🛑 Revert "In RemoveCellsFromPlayerShroud, don't call RemoveSource unless required."
**Type:** Anti-Decision
**Date:** 2025-11-24
**Subsystem:** Simulation
**Constraint:** *relationship change handling*
**Prevents:** Reversing this would cause crashes during player transitions to spectator mode, invalidating the logic that assumes the shroud is removed when a player is defeated.

[View PR](https://github.com/OpenRA/OpenRA/pull/22191)

---
