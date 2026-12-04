# This is a custom SecOps Dashboard (Kubernetes + PostgreSQL)
 This project is the showcase of a hardening , containerized SecOps dashboard deployed on a kubeadm cluster, demonastrating zero-trust secret management via tmpfs volume-mounted kubernetes secrets, ConfigMaps and external posgreSQL intergation.

Deploys the secops-tracker application on Kubernetes and connects it to PostgreSQL 16 (secops_db) on 192.168.8.206.

## Setup
1. Create the db-credentials secret with DB_USER and DB_PASSWORD.
2. Apply secops-dashboard.yml.
3. Configure return routing and pg_hba.conf as documented in docs/calico-postgres-networking.md.


Create the db-credentials secret with db_user and db_password:

a)Login to the postgresql

sudo -u postgres psql
b) Create database
CREATE DATABASE secops_db;

c) Create user
CREATE USER k8s_sec_app WITH ENCRYPTED PASSWORD 'SuperSecretCyberPassword2026!';
d) Grant permission to user k8s_sec_app
GRANT ALL PRIVILEGES ON DATABASE secops_db TO k8s_sec_app;

e) Access the databases  
\c secops_db
f) Then grant permsiion on schema to k8s_sec_app
GRANT ALL ON SCHEMA public TO k8s_sec_app;

CREATE TABLE security_incidents (
    id SERIAL PRIMARY KEY,
    cve_id VARCHAR(20) NOT NULL,
    severity VARCHAR(15) NOT NULL,
    status VARCHAR(20) NOT NULL,
    description TEXT NOT NULL
);

INSERT INTO security_incidents (cve_id, severity, status, description) VALUES
('CVE-2026-1042', 'CRITICAL', 'Mitigated', 'Unauthenticated RCE in edge API gateway'),
('CVE-2026-0891', 'HIGH', 'Investigating', 'Privilege escalation via misconfigured RBAC role'),
('CVE-2025-9914', 'MEDIUM', 'Open', 'Outdated TLS 1.1 cipher suite enabled on legacy ingress');

GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO k8s_sec_app;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO k8s_sec_app;
\q



g) Allow Remote Connections:
Edit /etc/postgresql/*/main/postgresql.conf and change listen_addresses:
listen_addresses = '*'

Edit /etc/postgresql/*/main/pg_hba.conf to allow your pods ' subnet (or 0.0.0.0/0 for a lab environment) to authenticate via scram-sha-256:
host    secops_db       k8s_sec_app     0.0.0.0/0               scram-sha-256

Restart PostgreSQL and allow port 5432 through the firewall:
sudo systemctl restart postgresql
sudo ufw allow 5432/tcp

