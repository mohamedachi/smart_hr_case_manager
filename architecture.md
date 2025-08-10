# Architecture — Smart HR Case Manager
- Interfaces: ServiceNow HRSD and Virtual Agent.
- Processing: RAG over HR policy docs, Gemini for clarifications and action planning.
- Orchestration: n8n executes provisioning, calendar invites, and notifications with human approval gates.
- Governance: audit logs, PII handling, and consent flows.
