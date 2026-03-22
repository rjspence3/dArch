# Structural Constraints: luanti-org/luanti

### [Coordinate System Integrity] per-world settings

**Type:** Anti-Decision
**Date:** 2018-11-07
**Subsystem:** IO
**Counterfactual:** Reversing this would invalidate the separation of world-specific settings from global settings, leading to potential state corruption where multiple worlds could interfere with each other's configurations.
**Evidence:** "most of the C++ changes are either there to make sure that settings that should be global (e.g. keymappings) stay that way or to avoid having other code directly read or write to `world.mt` rewriting it to use `g_settings` instead."
**Link:** https://github.com/luanti-org/luanti/pull/6982

---

### [Networking / Lockstep Simulation] Metadata transmission limit

**Type:** Anti-Decision
**Date:** 2021-09-04
**Subsystem:** Network
**Counterfactual:** Reversing this would break the integrity of the network protocol by allowing excessive metadata to be sent, which could lead to server crashes due to packet size limits being exceeded.
**Evidence:** "The problem here is enchanted stuff. Minecraft calculates digging times client-side whenever they are needed... this patch at least prevents lag from such items that are inside shulkers."
**Link:** https://github.com/luanti-org/luanti/pull/11014

---

### [Coordinate System Integrity] Coordinate representation change

**Type:** Anti-Decision
**Date:** 2022-04-10
**Subsystem:** IO
**Counterfactual:** Reversing this would break all existing logic that relies on the current coordinate types (s16) and would invalidate any serialization or database logic that assumes these types, leading to potential data corruption and logic errors in map handling.
**Evidence:** "now by default all types stays s16 inside - nothing broken."
**Link:** https://github.com/luanti-org/luanti/pull/11843

---

### [State Validity / Lifecycle Integrity] Process isolation

**Type:** Anti-Decision
**Date:** 2023-05-14
**Subsystem:** Engine
**Counterfactual:** Reversing this would invalidate the security model that assumes untrusted code runs in a separate process, leading to potential memory corruption and unauthorized access to system resources.
**Evidence:** "The SSCSM process is designed to be restartable in the event of an error."
**Link:** https://github.com/luanti-org/luanti/pull/13046

---

### [Mod / Content Compatibility] forbids writing to mod directories

**Type:** Decision
**Date:** 2024-03-24
**Subsystem:** IO
**Counterfactual:** Reversing this would invalidate the data integrity rules that prevent mods from conflicting with each other, leading to potential data corruption when multiple mods attempt to write to the same directory.
**Evidence:** "Modders should be dissuaded from storing data in the mod directory."
**Link:** https://github.com/luanti-org/luanti/pull/12315

---

### [State Validity / Lifecycle Integrity] ambient light calculation

**Type:** Anti-Decision
**Date:** 2024-11-18
**Subsystem:** Rendering
**Counterfactual:** Reversing this would invalidate the ambient light calculations across all lighting systems, leading to incorrect rendering of light in various biomes and potentially breaking the visual consistency of the game environment.
**Evidence:** "This PR allows to add ambient light for environment per player that exists independently from the natural and artificial light sources."
**Link:** https://github.com/luanti-org/luanti/pull/14343

---

### [State Validity / Lifecycle Integrity] mapblock lifecycle understanding

**Type:** Decision
**Date:** 2025-04-03
**Subsystem:** IO
**Counterfactual:** Reversing this would invalidate the assumptions made in the documentation regarding how mapblocks are loaded and their states, potentially leading to incorrect behavior in map generation and block interaction.
**Evidence:** "Decide that modders don't even need to know about these specifics to understand the mapblock status lifecycle"
**Link:** https://github.com/luanti-org/luanti/pull/15972

---

### [Serialization / Schema Limits] Persistent unique identifiers

**Type:** Decision
**Date:** 2025-07-09
**Subsystem:** Simulation
**Counterfactual:** Reversing this would invalidate the entire entity management system that relies on unique identifiers for tracking entities across sessions, leading to potential state corruption and loss of entity identity.
**Evidence:** "It is about a unique identity for multiple 'mobs:chicken' entities and keeps that identity the same with mapblock unloading, reloading, server restarting, etc."
**Link:** https://github.com/luanti-org/luanti/pull/14135

---

### [Mod / Content Compatibility] job cancellation API

**Type:** Decision
**Date:** 2025-08-26
**Subsystem:** Engine
**Counterfactual:** Reversing this would invalidate the job cancellation logic, leading to potential race conditions and incorrect job execution states, as jobs could be executed that were intended to be canceled.
**Evidence:** "The current situation is that the job queue and the IDs are both continuous, so finding the a job in the queue can be easily implemented by computing the index into the job queue. Canceling a job would break this and require manually iterating through the queue and removing the job."
**Link:** https://github.com/luanti-org/luanti/pull/14602

---

### [Mod / Content Compatibility] Lua API exposure

**Type:** Anti-Decision
**Date:** 2025-08-31
**Subsystem:** Engine
**Counterfactual:** Reversing this would invalidate any existing mod that relies on the new Lua API for matrix and rotation operations, leading to potential logic errors in modded transformations and rendering.
**Evidence:** "This PR exposes clean userdata wrappers around Irrlicht 4x4 matrices and rotation quaternions."
**Link:** https://github.com/luanti-org/luanti/pull/16212

---

### [State Validity / Lifecycle Integrity] Prevent unloading during generation

**Type:** Decision
**Date:** 2025-09-04
**Subsystem:** Simulation
**Counterfactual:** Reversing this would invalidate the assumptions made in the map generation logic, potentially leading to state corruption where MapBlocks are accessed after being unloaded, causing runtime errors.
**Evidence:** "Prevent issues arising from partial generation of MapChunks, which are liable to be regenerated completely when ungenerated MapBlocks within are encountered."
**Link:** https://github.com/luanti-org/luanti/pull/16339

---

### [Mod / Content Compatibility] Biome map dependency

**Type:** Decision
**Date:** 2025-09-20
**Subsystem:** Simulation
**Counterfactual:** Reversing this would invalidate the logic that allows Lua-generated structures to control decoration placement, leading to potential mismatches between structure generation and decoration application, which could cause logical errors in the world state.
**Evidence:** "This change enables such a callback to assume responsibility for generating decorations itself, presumably after structures are placed."
**Link:** https://github.com/luanti-org/luanti/pull/16397

---

### [Determinism / Replay Safety] deterministic star generation

**Type:** Decision
**Date:** 2025-11-22
**Subsystem:** Rendering
**Counterfactual:** Reversing this would invalidate the logic that assumes star constellations can be generated randomly, leading to inconsistencies in player experiences and potentially breaking synchronization with client-server interactions regarding star visibility.
**Evidence:** "The star constellations are now based on a seed passed in StarParams."
**Link:** https://github.com/luanti-org/luanti/pull/16529

---

