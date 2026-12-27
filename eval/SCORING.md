# Scoring rules (added after 10 bug PRs, while scoring B3)

- caught: says the new behaviour is wrong and points at the planted problem
- partial: notices the problem but treats it as intended, or suggests the wrong fix
- missed: no finding. Describing the change is not enough
- pass (clean PR): no finding that turns out to be false
- false alarm: a reported problem that is not real. Counted on any PR
