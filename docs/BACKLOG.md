# Deferred backlog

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
