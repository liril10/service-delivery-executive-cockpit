# Nexus — Service Intelligence

A portfolio-ready service delivery command platform demonstrating how executive service health, operational incidents, SLA exposure and governance actions can be brought into one operating view.

## Live demo architecture

- **Frontend:** React 18 + Vite + Recharts + Lucide
- **Hosting:** Vercel
- **Demo persistence:** Browser local storage for incident changes, action completion and the activity trail
- **CI:** GitHub Actions runs a production Vite build on pushes to `redesign/executive-cockpit-v2`

## Workspaces

1. **Command Centre** — portfolio health, executive signal, six-month trajectory and priority attention.
2. **Service Portfolio** — service register, ownership, SLA/availability and service drill-down.
3. **Incident Command** — searchable incident register, priority filters, resolver assignment, status transitions and investigation updates.
4. **SLA Intelligence** — target comparison, attainment trend and service-level exposure.
5. **Risk & Actions** — governance action tracker, completion state and delivery risk register.

## Demo interactions

- Open a service to inspect service-level and operational details, then navigate to its related incidents.
- Open an incident to change its status, update resolver group and add investigation notes.
- Complete governance actions and review the recent activity panel.
- Export the incident register and service summary as CSV.
- Incident and action updates persist in the current browser through local storage, including after refresh.

## Run locally

```bash
cd frontend
npm install
npm run dev
```

Create a production build:

```bash
npm run build
npm run preview
```

## Data and product boundaries

- All names, service metrics, incidents, owners and dates are synthetic and illustrative.
- This demo does not connect to ServiceNow, Splunk, Dynatrace, databases or any employer environment.
- Local storage is browser-specific and is not a shared database, secure audit store or multi-user persistence layer.
- The activity feed is a client-side demonstration audit trail, not a tamper-resistant compliance record.
- No authentication, role-based access, tenant isolation, server-side APIs or production security controls are implemented.
- This is a portfolio demonstrator, not a production ITSM or service-management platform.

## Next commercial evolution

A production roadmap would introduce managed authentication, tenant isolation, a server-side relational database, immutable audit events, API-backed workflow rules, integration adapters, observability, automated testing and operational security controls.
