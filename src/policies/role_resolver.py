from __future__ import annotations

from src.policies.policy_loader import load_access_policies


def role_allows_dataset(role: str, dataset: str) -> bool:
    roles = load_access_policies().get("roles", {})
    return dataset in roles.get(role, {}).get("allowed_datasets", [])


def role_is_aggregate_only(role: str) -> bool:
    roles = load_access_policies().get("roles", {})
    return bool(roles.get(role, {}).get("aggregate_only", False))
