# Architecture
Model proposals (future) -> independent policy -> simulated executor (future). Trusted state must be provided outside the model. Current core is a pure deterministic function; it does not authenticate, persist state, or execute actions. Never connect to live equipment.
