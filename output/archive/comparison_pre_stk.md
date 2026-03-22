# Comparative Analysis: godotengine/godot, OpenMW/openmw, luanti-org/luanti

## Structural Constraint Frequency
Constraint classes vs. % of projects containing at least one decision of this type.

| Constraint Class | % Projects | godotengine/godot | OpenMW/openmw | luanti-org/luanti |
|-|-------------------|---------------|-------------------|
| Integer vs Floating-Point Math | 67% | 5 | 0 | 8 |
| Mod / Content Compatibility | 33% | 0 | 0 | 1 |
| Determinism / Replay Safety | 33% | 0 | 0 | 3 |

## Insights

- **Universal Invariants:** Classes with >80% recurrence represent fundamental constraints of the genre/domain.
- **Specialized Constraints:** Classes with low recurrence may indicate unique architectural bets or sub-genre requirements.
