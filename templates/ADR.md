# Decision title

Status: proposed · Record date and reviewers before acceptance.

## Context and alternatives
<!-- Constraints, competing options and evidence. -->
## Decision and data flow
```mermaid
flowchart LR
  Client -->|submits| Service
  Service -.->|records| Audit
```
Example: the client submits a request; the service optionally records an audit event.
## Consequences
<!-- Risks, failure handling, validation and rollback owner. -->
