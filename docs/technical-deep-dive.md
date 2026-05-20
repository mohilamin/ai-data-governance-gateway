# Technical Deep Dive

The gateway simulates enterprise AI access controls locally. DuckDB acts as the warehouse, YAML acts as policy-as-code, deterministic rules simulate authorization and masking, and scorecards summarize governance risk. In production this could map to OPA, Unity Catalog, Snowflake masking policies, Immuta, Privacera, Purview, OpenMetadata, SIEM alerts, and identity-provider attributes.
