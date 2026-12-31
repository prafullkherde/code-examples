Problem
A microservice system needs an explicit way to state capacity limits so that planning and scaling decisions are grounded in data.

Context
The team has static benchmark numbers for each service (requests per second). They receive a projected traffic load and must know if the system can handle it and which service will become the bottleneck.

Decision
Use a fixture‑based capacity model that computes the minimum component capacity and reports it as the system bottleneck.

Implementation
Implemented `capacity_report` that takes a fixture dict and a desired load, returns the achievable throughput and a textual bottleneck report. A demo in `__main__` prints a JSON summary.

Validation
Unit tests cover loads below, equal to, and above the bottleneck capacity. The demo run shows a realistic fixture and confirms the report matches expectations.

Trade-offs
The model is simple and fast, suitable for early‑stage capacity discussions. It does not model queuing delays, burst handling, or dynamic scaling, so it may over‑ or under‑estimate real performance.

Limitations
Static capacities assume no runtime variability; real systems may have adaptive load balancing, auto‑scaling, or resource contention that this model cannot capture.
