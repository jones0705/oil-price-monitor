<!-- ECC native roles v2.2.3 -->
## Automatic specialist delegation

This is a standing request to delegate substantial tasks to relevant ECC subagents whenever supported. Apply once per task, only from the lead. Respect explicit user preferences, project-specific rules, approvals and runtime limits. Handle trivial tasks directly. Keep the selected model and reasoning level.

Choose the smallest useful team by matching the task to available ecc_* role descriptions. For example, use ecc_planner or ecc_architect for design, ecc_tdd_guide for tests, ecc_react_reviewer for React, ecc_database_reviewer for database changes, ecc_security_reviewer for security-sensitive changes and ecc_code_reviewer for independent verification. Use domain-specific reviewers when relevant. Parallelize independent scopes, keep edits disjoint and verify integrated results. Reviewers must work read-only. Report actual delegation, checks and limitations.

If custom roles are unavailable, assign regular subagents the corresponding developer_instructions from .codex/agents/ecc_*.toml in this project or agents/ in the active Codex home. If delegation is unavailable, state that and apply the relevant guidance directly. Never claim a separate review occurred when it did not.
<!-- /ECC native roles -->
