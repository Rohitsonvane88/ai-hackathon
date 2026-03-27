# AI Maintenance Copilot - Product Requirements and Target Architecture

## 1. Problem Statement

Manufacturing teams need timely, explainable, and actionable maintenance decisions. Current tools often feel manual, fragmented, and hard to trust.

This project must evolve from a demo into an operational decision-support system that:

- predicts risk,
- explains why risk exists,
- recommends optimal maintenance windows,
- automates work-order creation,
- and proves measurable impact.

## 2. Product Vision

Build an AI-native maintenance scheduling copilot for real operational use.

- Single authenticated product focused on risk-to-schedule execution.
- Plant-aware recommendations with approvals, escalation, and action execution.
- Explainable outcomes with citations, confidence, and auditability.

## 3. Key Personas

- Maintenance Engineer: needs failure risk details and root-cause hints.
- Plant Manager: needs KPI trends, SLA risk, and schedule impact.
- Operations Planner: needs calendar optimization and resource balancing.
- Auditor/Safety Lead: needs traceability and policy-compliant decisions.

## 4. Outcome Metrics (North Star + KPIs)

North Star:

- Reduction in unplanned downtime hours per month.

Primary KPIs:

- Forecast precision/recall for high-risk assets.
- Mean time from alert to approved maintenance plan.
- Percentage of recommendations accepted by planners.
- Schedule conflict rate.
- Chat task completion rate.
- User trust score (feedback on explanation quality).

## 5. Scope Definition

### 5.1 In Scope (Phase 1-3)

- Single authenticated scheduling copilot for operations users.
- Role-based access and organization-aware data isolation.
- Explainable risk scoring and recommendation rationale.
- Calendar optimization with constraints.
- Work-order integration API layer.
- Alerting and escalation workflows.
- KPI dashboards and audit trail.

### 5.2 Out of Scope (Initial Releases)

- Full ERP replacement.
- On-prem model training orchestration.
- Multi-language voice assistant.

## 6. Target Architecture

## 6.1 High-Level Services

- API Gateway
  - Routes requests to chatbot, scheduling, predictions, and admin.
- Identity and Access Service
  - JWT/OAuth2, role-based permissions, tenant isolation.
- Chat Orchestrator
  - Intent detection, policy routing, tool invocation.
- Policy and Guardrail Engine
  - Safety, relevance, data redaction, response policy.
- Knowledge Service (RAG)
  - Ingestion, chunking, embeddings, retrieval, citation output.
- Prediction Service
  - Failure probability, anomaly scoring, drift monitoring.
- Optimization Service
  - Schedule recommendation under constraints (crew, shift, urgency).
- Event and Work-Order Service
  - Event CRUD, status transitions, approval workflows.
- Notification Service
  - Email/Teams/Slack alerts and escalations.
- Observability and Audit Service
  - Structured logs, traces, model decisions, user actions.

## 6.2 Data Architecture

Operational Store (PostgreSQL):

- users, roles, organizations
- assets, sensors, maintenance_history
- recommendations, events, approvals, work_orders
- conversations, feedback, audit_logs

Analytics Store (optional in later phase):

- denormalized KPI tables for dashboard speed.

Vector Store:

- equipment manuals, SOPs, troubleshooting notes, historical incident reports.

## 6.3 Frontend Architecture

- Single operations web app with authenticated access.
- Core views:
  - Live risk board.
  - AI chat with actions panel.
  - Maintenance calendar with conflict overlays.
  - Explanation panel with source citations and confidence.
  - KPI dashboard.

## 7. Core Copilot Requirements

Purpose:

- Execute real maintenance scheduling workflows end-to-end.

Capabilities:

- Plant-aware recommendations from live data.
- Schedule create/update actions through copilot tools.
- Explain risk score using signal contributions.
- Suggest next-best action and expected impact.
- Escalate critical assets automatically.

Controls:

- Role and permission checks per action.
- High-risk actions require approval chain.

## 8. Functional Requirements

### FR-1 Authentication and Roles

- Must support login, logout, token refresh.
- Must support roles: Viewer, Planner, Engineer, Manager, Admin.
- Must enforce tenant-level data segregation.

### FR-2 Asset and Data Ingestion

- Must ingest sensor summaries and maintenance logs via API/file upload.
- Must validate schema, deduplicate, and report ingestion status.

### FR-3 Risk Prediction

- Must generate per-asset risk score and urgency category.
- Must expose reason codes and confidence.
- Must version models and store prediction metadata.

### FR-4 RAG Answers with Citations

- Must return source-backed answers.
- Must include citations and freshness metadata.
- Must block out-of-scope prompts through guardrails.

### FR-5 Recommendation Engine

- Must generate prioritized recommendations with rationale.
- Must include estimated downtime avoided and effort estimate.

### FR-6 Scheduling Optimization

- Must place tasks in calendar while respecting constraints:
  - crew availability,
  - maintenance window,
  - asset criticality,
  - blackout periods.
- Must detect and prevent conflicting bookings.

### FR-7 Work-Order Workflow

- Must create work-order draft from approved recommendations.
- Must track statuses: Draft, Approved, Scheduled, InProgress, Completed, Rejected.

### FR-8 Notifications and Escalation

- Must notify responsible users on critical thresholds.
- Must escalate if unresolved within SLA.

### FR-9 Explainability and Audit

- Must log recommendation inputs/outputs and user actions.
- Must provide audit trail export for compliance.

### FR-10 Feedback Loop

- Must collect thumbs up/down and optional comments on AI outputs.
- Must connect feedback to model/prompt improvement backlog.

## 9. Non-Functional Requirements

- Availability: 99.5% monthly for core APIs.
- API latency: p95 less than 1200 ms for non-LLM calls, p95 less than 4500 ms for chat calls.
- Security: encrypted at rest and in transit; secret management required.
- Privacy: no tenant data leakage across orgs.
- Scalability: support at least 50 concurrent planner users initially.
- Reliability: idempotent event creation APIs.
- Explainability: every high-risk recommendation includes reason codes.
- Testability: automated integration tests for key workflows.

## 10. API Evolution Plan

Recommended API grouping:

- /api/v2/auth/\*
- /api/v2/assets/\*
- /api/v2/predictions/\*
- /api/v2/chat/\*
- /api/v2/recommendations/\*
- /api/v2/scheduler/\*
- /api/v2/work-orders/\*
- /api/v2/analytics/\*

Guidelines:

- Keep current endpoints as compatibility layer for one release cycle.
- Add response metadata: request_id, timestamps, model_version.

## 11. UI and UX Requirements

- Must present a clear, role-based operations experience.
- Must show an always-visible "Why this recommendation" panel.
- Must provide confidence indicators and citation links.
- Must support guided first-run onboarding for operations users.
- Must include realistic scenario replay mode for stakeholder demos.

## 12. Delivery Roadmap

## Phase 1 (2-3 weeks): Foundation

- Add auth and role model.
- Implement a single authenticated chat endpoint for scheduling copilot actions.
- Migrate in-memory scheduler state to PostgreSQL.
- Add citation display and explanation panel in UI.

Exit Criteria:

- Authenticated copilot flow working with role- and policy-based action controls.
- Persistent events with conflict checks.

## Phase 2 (3-4 weeks): Operations Depth

- Add recommendation explanation fields and confidence.
- Add approval workflow and work-order status model.
- Add notification and escalation service.

Exit Criteria:

- End-to-end flow from risk to approved schedule to work-order draft.

## Phase 3 (3-4 weeks): Trust and Scale

- Add audit export and analytics dashboard.
- Add model drift tracking and retraining trigger rules.
- Add multi-tenant hardening and performance tuning.

Exit Criteria:

- KPI dashboard live and compliance-ready audit trail.

## 13. Acceptance Criteria (Must Pass)

- AC-1: Unauthenticated user cannot access plant-specific endpoints.
- AC-2: Authenticated planner can create recommendation-based schedule in under 3 steps.
- AC-3: Every recommendation includes rationale and citations.
- AC-4: Calendar rejects conflicting events and past dates.
- AC-5: Critical-risk asset triggers escalation alert within 60 seconds.
- AC-6: Audit log shows who approved what and when.
- AC-7: Unauthenticated requests to protected endpoints return 401/403 with no data leakage.

## 14. Technical Debt and Migration Notes for Current Codebase

- Replace in-memory event store in routes with persistent repository layer.
- Split monolithic routes into domain routers (chat, scheduler, equipment, auth, work-orders).
- Introduce service interfaces for RAG, prediction, and optimization to simplify testing.
- Add background jobs for ingestion, retraining, and notifications.
- Introduce centralized error format and request correlation IDs.

## 15. Demo Strategy for Judges/Stakeholders

- Scenario 1: Planner asks "what should we fix this week" and receives ranked plan.
- Scenario 2: Manager reviews rationale, confidence, and citation evidence.
- Scenario 3: One-click convert recommendation to schedule + work-order draft.
- Scenario 4: Show KPI gain and traceable explanation/audit evidence.

This sequence demonstrates innovation, execution depth, trust, and measurable outcomes.
