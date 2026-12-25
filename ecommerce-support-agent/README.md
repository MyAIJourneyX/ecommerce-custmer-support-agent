# E-commerce customer service AI agent

Starter prototype built with LangChain 1.x (runs on LangGraph). It answers policy
questions, checks order status, requests refunds with staff approval and opens
support cases. **All data is fake and no external system is connected.**

## Quick start (Python 3.11+)

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # add your API key
    python -m app.cli

Try: `Where is order A100?`, `What is the return policy?`, `Please refund A100`.

## Tests

    python -m unittest discover -s tests -v   # business rules, no API key needed
    python -m evals.run_evals                 # calls the model, costs money

## Layout

| Path | Purpose |
|---|---|
| app/services.py | Business rules and fake data (replace with real APIs) |
| app/tools.py | Functions the model may call |
| app/agent.py | Model, memory and guardrails |
| app/cli.py | Chat loop with refund approval |
| app/knowledge.py | Keyword search (stand-in for RAG) |
| knowledge/ | Policy documents (sample text, use your own) |
| db/schema.sql | Starting PostgreSQL tables, not yet used by the code |
| docs/ | Architecture, build plan, AI concepts |

## Before production

- Replace the hard-coded customer in `app/cli.py` with real authentication.
- Connect PostgreSQL, Stripe (test mode first, with idempotency keys), Salesforce and the ERP.
- Store conversation memory in a database, not in process memory.
- Separate the staff approval screen from the customer chat.
- Add PII handling, rate limits, monitoring and a web API.
- Make refunds safe when two requests arrive at once (database transaction).
