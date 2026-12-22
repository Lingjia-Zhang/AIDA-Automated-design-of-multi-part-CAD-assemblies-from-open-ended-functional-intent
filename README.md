# AIDA

**Multi-part CAD assembly design from open-ended functional requirements**

AIDA explores the transition from functional design briefs to structured assembly specifications and geometric CAD assemblies. The workflow is organized into four connected stages: **design semantics**, **assembly intent**, **assembly realization contract**, and **assembled geometry**. A global supervisor coordinates specialist modules across these stages.

## Repository contents

- **code/** — software module organization, architecture documentation, and prompt asset hierarchy.
- **data/** — representative task inputs, including original design briefs and task-level geometric constraints.

## Workflow overview

1. **Design semantics:** interpret the functional brief and identify relevant design requirements.
2. **Assembly intent:** develop part roles, interactions, and assembly-level intent.
3. **Assembly realization contract:** organize geometric and interface specifications for realization.
4. **Assembled geometry:** construct, assemble, and check CAD geometry.

The global supervisor coordinates specialist tasks, reviews feedback, and determines whether to advance or revisit design decisions.

## Explore the examples

The JSON files under data/examples/ describe representative design task inputs. To list the included cases using Python 3.10 or newer:

```bash
python code/list_examples.py
```

For the software module inventory, see code/ARCHITECTURE.md.

## Updates and data availability

This repository will be maintained and progressively updated as code organization, documentation, and research data are curated. **Additional research data may be made available by the authors upon reasonable request, subject to availability and applicable sharing requirements.**

## Citation

If you use AIDA in academic work, please cite the associated AIDA research paper. Publication details will be added here when available.
