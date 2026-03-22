# Structural Constraints: supertuxkart/stk-code

### [Serialization / Schema Limits] URL handling in translations

**Type:** Anti-Decision
**Date:** 2020-10-01
**Subsystem:** IO
**Counterfactual:** Reversing this would invalidate the logic that assumes URLs are handled as placeholders, which could lead to incorrect URL formatting in translations and break the expected behavior of the translation system.
**Evidence:** "the proper solution is to provide the url from STK, and not making it part of the translation."
**Link:** https://github.com/supertuxkart/stk-code/pull/2915

---

### [State Validity / Lifecycle Integrity] timing management constraint

**Type:** Anti-Decision
**Date:** 2023-11-12
**Subsystem:** Simulation
**Counterfactual:** Reversing this would invalidate the timing logic that assumes the clock cannot be paused during gameplay, leading to potential state inconsistencies and incorrect game flow.
**Evidence:** "it pauses the timing when a goal is scored, and unpauses it when game is relaunched."
**Link:** https://github.com/supertuxkart/stk-code/pull/4918

---

### [Determinism / Replay Safety] Random number generation

**Type:** Decision
**Date:** 2025-07-19
**Subsystem:** Network
**Counterfactual:** Reversing this would break the assumptions made about random number generation in network multiplayer, potentially leading to desynchronized game states across clients.
**Evidence:** "any changes in random generator may affect network multiplayer."
**Link:** https://github.com/supertuxkart/stk-code/pull/5463

---

