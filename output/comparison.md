# Comparative Analysis: OpenRA/OpenRA, godotengine/godot, luanti-org/luanti, OpenMW/openmw, supertuxkart/stk-code

## Structural Constraint Frequency
Constraint classes vs. % of projects containing at least one decision of this type.

| Constraint Class | % Projects | OpenRA/OpenRA | godotengine/godot | luanti-org/luanti | OpenMW/openmw | supertuxkart/stk-code |
|-|---------------|-------------------|-------------------|---------------|-----------------------|
| State Validity / Lifecycle Integrity | 80% | 1 | 2 | 4 | 0 | 1 |
| Determinism / Replay Safety | 40% | 0 | 0 | 1 | 0 | 1 |
| Serialization / Schema Limits | 40% | 0 | 0 | 1 | 0 | 1 |
| Mod / Content Compatibility | 20% | 0 | 0 | 4 | 0 | 0 |
| Networking / Lockstep Simulation | 20% | 0 | 0 | 1 | 0 | 0 |
| Tooling ↔ Runtime Invariants | 20% | 0 | 3 | 0 | 0 | 0 |
| Coordinate System Integrity | 20% | 0 | 0 | 2 | 0 | 0 |

## Insights

- **Universal Invariants:** Classes with >80% recurrence represent fundamental constraints of the genre/domain.
- **Specialized Constraints:** Classes with low recurrence may indicate unique architectural bets or sub-genre requirements.
