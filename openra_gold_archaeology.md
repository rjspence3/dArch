# Decision Archaeology: OpenRA/OpenRA

**Generations:** 2 structural constraints found.

The following decisions define the core architectural constraints of OpenRA, specifically rejecting attempts to introduce mutable state, mismatched simulation coupling, or self-referential definitions.

---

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

