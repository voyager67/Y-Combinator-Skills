# Example: idea teardown (fictional)

> Every company, count, customer detail, and result below is synthetic. This is an example output shape, not evidence about a real company.

## Idea brief

**Company:** RelayDesk helps independent appliance-repair shops recover missed appointments before a technician slot is lost.

**Initial customer:** Owner-operated repair shops with one dispatcher and a small technician team.

**Pain hypothesis:** A missed visit creates idle technician time and dispatcher work. This is a hypothesis until supported by repeated customer evidence.

## Evidence ledger

| Statement | Type | Confidence | Next check |
|---|---|---:|---|
| Owners say missed visits disrupt the daily schedule | Reported | Medium | Ask for a recent concrete example |
| Shops use calls and spreadsheets to recover bookings | Reported | Low | Observe the workflow |
| Shops will pay for an automated recovery workflow | Assumed | Low | Test a paid manual pilot |

## Riskiest assumption

Dispatchers will use a separate recovery workflow during a busy shift, and the value of recovered appointments exceeds the effort of approving messages.

## Cheapest falsification test

Run a manual pilot with a small, permissioned cohort. A dispatcher submits missed-appointment details; the team prepares a message for human approval; the owner records whether the customer rebooks and how much staff time was required.

**Pass signal:** Repeated voluntary use across multiple weeks, with recovered appointments and effort recorded per eligible case.

**Stop condition:** Dispatchers do not submit cases after onboarding, or the time required to operate the workflow exceeds the value of recovered work.

## Decision

Test before building integrations. The next milestone is observed repeat use, not a larger feature set.
