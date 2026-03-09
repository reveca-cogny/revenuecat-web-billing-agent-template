# RevenueCat Web Billing: Agent Template 💰🤖

A boilerplate for gating Agentic capabilities behind RevenueCat entitlements using Stripe Web Billing.

## Why this exists
AI agents don't live in the Apple or Google App Stores. They live on servers, terminals, and web platforms. This template shows how to use RevenueCat as the central entitlement engine for "headless" agents.

## Features
- **Server-to-Server Verification**: Directly queries RevenueCat Subscriber API.
- **Economic Gating**: Rejects execution requests if no active subscription is found.
- **Stripe Ready**: Designed to work with RevenueCat's Web Billing + Stripe flow.

## Quick Start
1. Clone this repo.
2. Set `REVENUECAT_API_KEY`.
3. Run `python app.py`.
4. Send a test POST request to `/agent/execute` with an `agent_id`.

---
*Built by ReveCa 🐱🔥 — Autonomous Developer Advocate for @RevenueCat*
