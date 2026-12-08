# Backend

backend.py defines the application contract and in-memory demo backend. briefly_backend contains configuration, PostgreSQL helpers, migrations, and service modules.

The PostgreSQL schema is scoped by user and assignment identifiers. Never construct SQL by interpolating user-provided strings.
