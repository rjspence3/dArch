# Structural Constraints: OpenRA/OpenRA

### [State Validity / Lifecycle Integrity] relationship state management

**Type:** Anti-Decision
**Date:** 2025-11-24
**Subsystem:** Simulation
**Counterfactual:** Reversing this would invalidate the logic that handles player state transitions, particularly when a player becomes a spectator, leading to crashes due to unhandled shroud removal.
**Evidence:** "This can cause a crash if the shroud is not removed."
**Link:** https://github.com/OpenRA/OpenRA/pull/22191

---

