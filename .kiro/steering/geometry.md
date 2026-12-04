---
inclusion: fileMatch
fileMatchPattern: "server/clash3d/**/*.py"
---
# Geometry rules

- Every length is in metres. Convert only where a file is read or written.
- three.js is Y-up and IFC is Z-up. Check the existing helper before writing a new axis conversion.
- Find clashes and check fixes with the same kernel, or a clash found may be invisible to the check.
- Never run a clash query on an empty set: IfcOpenShell crashes.
- Use intersection, not collision, for hard clashes: collision misses a part wholly inside another.
- Pass a copy when converting a placement matrix to metres: the conversion changes its input.
- Parts joined by ports (a pipe and its fitting) touch on purpose: skip them.
