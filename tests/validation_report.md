# Test Validation Report

Detailed comparison of Inputs vs Validator Outputs.

## case_01: Add 'skirmish' prefix to lobby title for clarity ✅ PASS
**Input:**
- **Constraint:** `Lobby titles must always be prefixed with mode type to prevent user confusion.`
- **Counterfactual:** `If we remove the prefix, users will be confused about the game mode.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `PolicyOrTuning`

**Actual:**
- Included: No
- Reason: `PolicyOrTuning`
---
## case_02: Refactor trait initialization order for network sync ✅ PASS
**Input:**
- **Constraint:** `Trait initialization must be deterministic and ordered by Trait ID.`
- **Counterfactual:** `If traits initialize in random order, clients will generate different game states, breaking network determinism and replays.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: Yes
- Type: `Decision`
- Level: `L3`

**Actual:**
- Included: Yes
- Type: `Decision`
- Level: `L3`
- Grade: `Strong`
---
## case_03: Reject: Allow arbitrary frame rates in logic tick ✅ PASS
**Input:**
- **Constraint:** `Game logic must update at a fixed discrete time step (lock-step).`
- **Counterfactual:** `If we allow variable time steps, the lock-step network protocol will fail to synchronize inputs across clients.`
- **Event:** `closed` | **Quotes:** 2

**Expected:**
- Included: Yes
- Type: `Anti-Decision`
- Level: `L3`

**Actual:**
- Included: Yes
- Type: `Anti-Decision`
- Level: `L3`
- Grade: `Strong`
---
## case_04: Revert 'Optimize sprite rendering by batching generic textures' ✅ PASS
**Input:**
- **Constraint:** `Texture atlas layout must preserve legacy mod offsets.`
- **Counterfactual:** `If we re-enable this batching, 90% of community mods will render broken assets because they depend on static atlas coordinates.`
- **Event:** `reverted` | **Quotes:** 2

**Expected:**
- Included: Yes
- Type: `Decision`
- Level: `L3`

**Actual:**
- Included: Yes
- Type: `Decision`
- Level: `L3`
- Grade: `Strong`
---
## case_05: Add support for 4-player coop in campaign ✅ PASS
**Input:**
- **Constraint:** `Campaigns are limited to single-player.`
- **Counterfactual:** `If we add coop, it would take too much work.`
- **Event:** `closed` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `NoDecision`

**Actual:**
- Included: No
- Reason: `NoDecision`
---
## case_06: WontFix: Upgrade to .NET 8 preview ✅ PASS
**Input:**
- **Constraint:** `Must stay on .NET 6.`
- **Counterfactual:** `If we upgrade, things might break.`
- **Event:** `closed` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `NoEvidence`

**Actual:**
- Included: No
- Reason: `NoEvidence`
---
## case_07: Update maintenance scripts to python 3.11 ✅ PASS
**Input:**
- **Constraint:** `Maintenance scripts must be Python 3.11.`
- **Counterfactual:** `If we don't upgrade, scripts run 10% slower.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `PolicyOrTuning`

**Actual:**
- Included: No
- Reason: `PolicyOrTuning`
---
## case_08: Decrease tank damage by 5% ✅ PASS
**Input:**
- **Constraint:** `Tank damage must be carefully balanced.`
- **Counterfactual:** `If we keep damage high, the mid-game is unfair.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `PolicyOrTuning`

**Actual:**
- Included: No
- Reason: `PolicyOrTuning`
---
## case_09: Enforce singleton pattern on map manager ✅ PASS
**Input:**
- **Constraint:** `MapManager must be a singleton.`
- **Counterfactual:** `If it's not a singleton, the code that expects a singleton will crash.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `CircularCounterfactual`

**Actual:**
- Included: No
- Reason: `CircularCounterfactual`
---
## case_10: Fix save game serialization limits ✅ PASS
**Input:**
- **Constraint:** `Save game data must be streamed, not buffered.`
- **Counterfactual:** `If we buffer the whole save, we exceed the 16MB engine limit, causing save corruption on large maps.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: Yes
- Type: `Decision`
- Level: `L2`

**Actual:**
- Included: Yes
- Type: `Decision`
- Level: `L2`
- Grade: `Strong`
---
## case_11: Reject: Use UDP for file transfer ✅ PASS
**Input:**
- **Constraint:** `Asset transfer must use TCP.`
- **Counterfactual:** `We want reliable transfers.`
- **Event:** `closed` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `WeakCounterfactual`

**Actual:**
- Included: No
- Reason: `WeakCounterfactual`
---
## case_12: Structural change to pathfinder without quotes ✅ PASS
**Input:**
- **Constraint:** `Pathfinder must use A*.`
- **Counterfactual:** `If we use Dijkstra, it's too slow for real-time constraints.`
- **Event:** `merged` | **Quotes:** 0

**Expected:**
- Included: No
- Reason: `NoEvidence`

**Actual:**
- Included: No
- Reason: `NoEvidence`
---
## case_13: RFC: Maybe adjust tick rate? ✅ PASS
**Input:**
- **Constraint:** `We might prefer not to change the tick rate because of network sync.`
- **Counterfactual:** `If we did this, it could maybe desync clients.`
- **Event:** `closed` | **Quotes:** 1

**Expected:**
- Included: Yes
- Type: `Anti-Decision`
- Level: `L3`

**Actual:**
- Included: Yes
- Type: `Anti-Decision`
- Level: `L3`
- Grade: `Strong`
---
## case_14: Enforce integer position math ✅ PASS
**Input:**
- **Constraint:** `Must use integer math for position.`
- **Counterfactual:** `Floats cause non-deterministic behavior across platforms.`
- **Event:** `merged` | **Quotes:** 1

**Expected:**
- Included: Yes
- Type: `Decision`
- Level: `L3`

**Actual:**
- Included: Yes
- Type: `Decision`
- Level: `L3`
- Grade: `Strong`
---
## case_15: Add Superweapon to Faction B ✅ PASS
**Input:**
- **Constraint:** `Faction B design forbids superweapons.`
- **Counterfactual:** `Adding this would violate the 'scrappy underdogs' theme invariant.`
- **Event:** `closed` | **Quotes:** 1

**Expected:**
- Included: Yes
- Type: `Anti-Decision`
- Level: `L2`

**Actual:**
- Included: Yes
- Type: `Anti-Decision`
- Level: `L2`
- Grade: `Strong`
---
## case_16: Change button color to red ✅ PASS
**Input:**
- **Constraint:** `Quit button must be red for determinism.`
- **Counterfactual:** `If it's blue, users clarify is low regarding determinism.`
- **Event:** `merged` | **Quotes:** 2

**Expected:**
- Included: No
- Reason: `PolicyOrTuning`

**Actual:**
- Included: No
- Reason: `PolicyOrTuning`
---
## case_17: Increase unit cap to 500 ✅ PASS
**Input:**
- **Constraint:** `Unit cap must be under 255 unless schema changes.`
- **Counterfactual:** `Changing this requires bumping the bitmask in the save file schema.`
- **Event:** `merged` | **Quotes:** 1

**Expected:**
- Included: Yes
- Type: `Decision`
- Level: `L2`

**Actual:**
- Included: Yes
- Type: `Decision`
- Level: `L2`
- Grade: `Strong`
---
## case_18: Refactor renderer to be more modular ✅ PASS
**Input:**
- **Constraint:** `Renderer should be modular.`
- **Counterfactual:** `This makes the code nicer to read.`
- **Event:** `merged` | **Quotes:** 1

**Expected:**
- Included: No
- Reason: `WeakCounterfactual`

**Actual:**
- Included: No
- Reason: `WeakCounterfactual`
---