# Calico and PostgreSQL Networking Notes

- Ensure databse host ip , here my ip is  192.168.8.206 has a route back to pod subnet 192.168.180.192/26 via 192.168.8.202 (or use SNAT/masquerading).
- Allow 192.168.180.192/26 (here this should be your pod subnet) for secops_db and k8s_sec_app in /etc/postgresql/16/main/pg_hba.conf, then run sudo systemctl reload postgresql.
