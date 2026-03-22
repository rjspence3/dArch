# Test Strategy: Decision Archaeology Extractor

## 1. Overview
This test plan defines the validation strategy for the "Decision Archaeology" extractor. The goal is to ensure the system correctly identifies **structural constraints** (Level 2 & 3) while rejecting ephemeral changes like UX policy, tuning, and "fake" constraints. 

We are adopting a **black-box testing approach** using simulated extracted inputs (fixtures) to verify the logic without needing live GitHub API calls.

## 2. Goals
- **Eliminate False Positives:** Prevent merged PRs, UX polishes, and gameplay tuning from being promoted to "structural invariants".
- **Enforce Counterfactual Rigor:** Ensure every included item has a "Strong" counterfactual that explicitly names cross-cutting collateral damage (e.g., serialization, determinism).
- **Prioritize Anti-Decisions:** Validate that Reverts and "Won't Fix" decisions are preferred when they reveal hidden constraints.
- **Verify Evidence Alignment:** Ensure that the quotes provided actually support the claimed structural constraint.

## 3. Test Methodology
We will use a data-driven test suite where the input is a JSON object simulating the LLM's raw extraction candidate, and the output is a set of assertions about how the system should classify it.

### 3.1 Hard Rules to Enforce
1.  **Inclusion Gate:** `constraint_level` must be `L2` or `L3` AND `counterfactual_grade` must be `Strong`.
2.  **Collateral Check:** A `Strong` counterfactual *must* mention at least one key collateral class (e.g., `determinism`, `serialization`, `mod compatibility`).
3.  **Topic Filtering:** Reject if the counterfactual only mentions "UX", "balance", "confusion", or "clean code".
4.  **Evidence Check:** If `include=true`, `evidence_quotes` must be non-empty.

## 4. Failure Modes Coverage
The test suite explicitly covers these known failure modes:
1.  **UX Promotion:** "New button added" -> Incorrectly flagged as L2 Architecture. -> **EXPECT: Exclude**
2.  **Circular Logic:** "We can't change X because X depends on it." -> **EXPECT: Exclude (Weak Counterfactual)**
3.  **Ghost Constraints:** "Invariant is maintenance" -> **EXPECT: Exclude**
4.  **Tuning Masquerade:** "Changed damage from 10 to 20" -> Incorrectly flagged as L1/L2. -> **EXPECT: Exclude**

## 5. Fixture Definitions
We will generate `fixtures/decision_fixtures.json` containing 12+ cases covering:
- Merged PRs (UX vs. True Invariant)
- Closed PRs (Anti-Decisions)
- Reverts (Revealed Constraints)
- Edge cases (No Closure, Thin Rationale, Token Bait)

## 6. Execution (Future Work)
These tests should be run part of the CI/CD pipeline. The recommended runner is `pytest`.
