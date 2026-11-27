---
title: "Comparative Analysis of Software Development Methodologies: Agile vs Waterfall"
permalink: /artefacts/02-unit4-comparative-analysis/paper/
---

# Comparative Analysis of Software Development Methodologies: Agile vs Waterfall

*Philip C. Asiala. Formative activity, Unit 4 — Software Engineering, Launch into Computing (LIC25_PCOM7E), University of Essex Online, October 2026 A. See the [artefact note]({{ "/artefacts/02-unit4-comparative-analysis/" | relative_url }}) and [module page]({{ "/modules/02-launch-into-computing/" | relative_url }}).*

This comparison of Agile and Waterfall is shaped as much by my professional experience as by the unit literature. In theory, Waterfall is often recommended for large, regulated, multi-stakeholder programmes. In practice, that is not what I have seen work. At the USDA, we used **SAFe** (Scaled Agile Framework) for precisely the class of work textbooks still associate with Waterfall: many teams, enterprise integration, auditability, and governance pressure. That experience drives my conclusion: for small efforts use team-level Agile; for large efforts use SAFe or another scaled Agile framework—not a return to sequential Waterfall.

## Flexibility and adaptability

Waterfall is sequential and plan-driven: requirements are fixed early, then design, implementation, testing, and release follow in order (Sommerville, 2016). Its weakness is adaptability. Once phases are “closed,” change is slow and expensive. Agile assumes change. Short iterations, prioritised backlogs, and continuous stakeholder feedback let teams absorb new information without restarting the programme (Beck et al., 2001). From a delivery perspective, that flexibility is not optional in modern systems work—policy, integrations, and user needs move too quickly for a frozen specification to remain honest for long.

## Suitability for small vs large projects

For **small, single-team products**, lightweight Agile (Scrum or Kanban) remains the right fit: low ceremony, fast feedback, and direct collaboration. Waterfall adds planning cost without buying proportional control.

For **large programmes**, my USDA experience contradicts the usual textbook split. The “large / regulated / multi-channel” case was not handled with Waterfall; it was handled with **SAFe**, which keeps iterative delivery while adding portfolio alignment, architecture runways, programme increments, and compliance-oriented evidence (Scaled Agile, 2023). In other words, the use case often used to justify Waterfall was exactly where we scaled Agile instead. Single-team Agile alone can break down at that size through coordination failure; Waterfall breaks down through late integration and brittle requirements. Scaled Agile was the operating model that let large teams move quickly without abandoning governance.

## Risk management and quality assurance

Waterfall concentrates discovery late: wrong requirements and defects often appear after heavy build investment (Sommerville, 2016). Agile and SAFe push validation earlier through demos, automated tests, continuous integration, and inspect-and-adapt cycles. In governed environments, documentation and audit artefacts still matter—but in my experience they can sit inside an Agile/SAFe operating rhythm rather than forcing a full sequential lifecycle. The real risk is weak practice (ceremony without engineering discipline), not the absence of Waterfall.

## Recommendation (experience-led)

Drawing on both the literature and my USDA SAFe delivery experience, I recommend:

- **Small / single-team work:** Agile (Scrum or Kanban).
- **Large, multi-team, or highly governed programmes:** **SAFe or another large-scale Agile framework**.
- **Waterfall:** useful as a historical contrast and occasional contractual language—not as my preferred method for the large, serious programmes where it is still often prescribed.

That outcome is deliberate: my experience did not show Waterfall winning the “big government / high-control” case. It showed scaled Agile absorbing that case while preserving iterative delivery.

## References

Beck, K. et al. (2001) *Manifesto for Agile Software Development*. Available at: https://agilemanifesto.org/ (Accessed: 27 November 2026).

Scaled Agile (2023) *SAFe 6.0 Framework*. Available at: https://scaledagileframework.com/ (Accessed: 27 November 2026).

Sommerville, I. (2016) *Software Engineering*. 10th edn. Harlow: Pearson.
