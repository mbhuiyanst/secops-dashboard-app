# SecOps Dashboard (Kubernetes + PostgreSQL)

Deploys the secops-tracker application on Kubernetes and connects it to PostgreSQL 16 (secops_db) on 192.168.8.206.

## Setup
1. Create the db-credentials secret with DB_USER and DB_PASSWORD.
2. Apply secops-dashboard.yml.
3. Configure return routing and pg_hba.conf as documented in docs/calico-postgres-networking.md.
