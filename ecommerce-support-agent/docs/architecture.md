# Architecture

```mermaid
flowchart TD
  C[Customer] --> A[AI agent]
  A <--> M[Memory]
  A <--> K[Policy search]
  A --> T[Tools]
  T --> P[(PostgreSQL)]
  T --> S[Stripe]
  T --> F[Salesforce]
  T --> E[ERP]
  A -->|refund| H[Staff approval]
  A --> C
```

This is the target design. Today the tools use sample data only.
Input and output guardrails from the design are not yet separate components.
