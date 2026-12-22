# Code organization

The directory follows the AIDA software module layout. Package names and file paths provide a navigable map of the design workflow, while the prompt asset directory is organized by stage.

- **src/output_v4/** — design-state and specialist workflow components.
- **src/agcad_experiments/** — assembly experiment coordination and staging.
- **src/c_layout/** — geometric arrangement and layout constraints.
- **src/D_part_generation/** — part-level CAD generation interfaces.
- **src/geometric_solver/** — geometric and interface constraint handling.
- **src/e_assembly/** — CAD assembly construction.
- **prompts/** — prompt asset organization grouped by workflow stage.

See ARCHITECTURE.md for the complete module inventory.

Included: **49 Python source module paths** and **69 prompt asset paths**.
