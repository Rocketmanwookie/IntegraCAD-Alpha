# Prioritized backlog

## Priority order outside the current IntegraCAD Alpha delivery

1. **Local AI / AI / agent-and-skill training — top tier.** Build practical,
   local capability for training, evaluating and operating agents and skills.
2. **Online dropshipping business — high importance.** Treat as a separate
   business project with its own product, legal, tax, fulfillment and customer
   service decisions; do not mix its data or credentials into engineering
   projects.
3. **Job search and résumé website — nearly as important as IntegraCAD Alpha.**
   Start after IntegraCAD Alpha and priorities 1–2. The site should present
   IntegraCAD Alpha and OpenCAD Alpha to potential employers, and include the
   demonstrator projects below as concise, working portfolio evidence.
   1. PID loop-tuning trainer web app.
   2. Digital-twin representation teaching tool.
   3. Clifford demonstration of robotic kinematics.
4. **KeyPromt Lite.** Define its intended user, inputs, outputs and delivery
   surface before implementation.
5. **KHIPOS.** Define its intended user, inputs, outputs and delivery surface
   before implementation.

These are sequenced after the immediate Alpha deliverables unless you
explicitly reprioritize them.

## Home lab and always-on life-coach agent — back burner

Defer hardware purchases, local-model hosting and 24/7 agent deployment until
the active IntegraCAD Alpha and job-search priorities permit it. When resumed,
start with a low-power used business mini PC; do not let a home-lab build delay
current software deliverables.

After IntegraCAD Alpha has completed its hands-on acceptance, enable a daily
used-hardware scan for unusually good U.S. deals. Consider rack servers,
GPU-ready workstations, Tesla/Quadro compute accelerators, ECC memory,
enterprise SSDs and networking equipment; report only listings with complete
specifications, shipping and total-price caveats. Do not purchase anything
without explicit approval.

## Potential FreeCAD documentation contribution

Prepare a small, reviewable documentation proposal that distinguishes legacy
`Init.py` / `InitGui.py` workbenches from modern namespaced workbenches using
`package.xml` and `freecad/<Package>/init_gui.py`. Base it on current official
FreeCAD documentation and the starter kit. Do not submit or publish an
external change without your approval.

## Rust field engineering companion — back burner

Do not begin this work until IntegraCAD Alpha has delivered and been
hands-on tested as a FreeCAD workbench.

**Intent:** create a portable Rust electrical-engineering package and tablet
field application. It is not a FreeCAD rewrite and does not replace FreeCAD
for authoring CAD or fabrication drawings.

**Candidate handoff capabilities:**

- resolve an I/O point from field device through terminals to PLC hardware;
- present sourced infeed facts, unresolved data and review requirements;
- verify installed device CAD/article/terminal metadata against the approved
  project record; and
- navigate machine operation as a flowchart/workflow assembled from reviewed
  I/O, circuits, loads and safety functions.

**Delivery boundary:** start read-only from a versioned export containing
project records, evidence references, framed device/panel views and drawings.
Field observations must return as proposed changes with person/time
attribution; they cannot silently modify approved engineering data.

**Initial technical slice:** deterministic electrical connectivity and wire
schedule resolution, independent of FreeCAD, Qt, OpenCascade and Coin3D.
