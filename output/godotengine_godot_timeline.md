# Structural Constraints: godotengine/godot

### [Tooling ↔ Runtime Invariants] requires compositor support

**Type:** Decision
**Date:** 2025-09-22
**Subsystem:** UI
**Counterfactual:** Reversing this would invalidate the assumptions made in the icon management logic that relies on the presence of a compositor supporting this protocol, potentially leading to crashes or undefined behavior when trying to set icons.
**Evidence:** "Requires a compositor which supports it."
**Link:** https://github.com/godotengine/godot/pull/107096

---

### [State Validity / Lifecycle Integrity] unique node identification

**Type:** Decision
**Date:** 2025-10-06
**Subsystem:** Engine
**Counterfactual:** Reversing this would break the integrity of scene inheritance, leading to potential loss of references and state corruption when nodes are renamed or moved, which would disrupt the expected behavior of the scene graph.
**Evidence:** "This PR is only to not lose track of the node when renamed in the parent scene."
**Link:** https://github.com/godotengine/godot/pull/106837

---

### [State Validity / Lifecycle Integrity] group management consistency

**Type:** Anti-Decision
**Date:** 2025-11-20
**Subsystem:** UI
**Counterfactual:** Reversing this would invalidate the logic that assumes all selected nodes are correctly added or removed from groups, potentially leading to state corruption where nodes are incorrectly grouped or ungrouped.
**Evidence:** "When adding a selection to a group, all selected nodes are added. When removing a selection from a group, all selected nodes that were previously in the group are now removed."
**Link:** https://github.com/godotengine/godot/pull/109812

---

### [Tooling ↔ Runtime Invariants] joystick input integration

**Type:** Anti-Decision
**Date:** 2025-12-26
**Subsystem:** IO
**Counterfactual:** Reversing this would invalidate the joystick input handling logic that assumes SDL integration across Android, iOS, visionOS, and Web, leading to inconsistent input behavior and potential crashes.
**Evidence:** "I decided it's not really worth it to integrate SDL's Android and web joystick drivers since that wouldn't fix a lot of issues and it might introduce regressions."
**Link:** https://github.com/godotengine/godot/pull/109645

---

### [Tooling ↔ Runtime Invariants] EGL context preservation

**Type:** Anti-Decision
**Date:** 2026-01-06
**Subsystem:** Rendering
**Counterfactual:** Reversing this would invalidate the shader lifecycle management logic, leading to potential shader object corruption and application crashes on Adreno 5XX GPUs.
**Evidence:** "Disable EGL context preservation for Adreno 5XX GPUs to force full context recreation, preventing shader object corruption."
**Link:** https://github.com/godotengine/godot/pull/112640

---

