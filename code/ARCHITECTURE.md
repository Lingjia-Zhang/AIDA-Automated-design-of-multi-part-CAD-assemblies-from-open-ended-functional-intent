# AIDA module inventory

The paths below follow the original source tree and describe how the project is organized.

## Modules

### D_part_generation/

CAD part generation and geometric preflight interfaces.

- src/D_part_generation/__init__.py
- src/D_part_generation/cad_agent.py
- src/D_part_generation/cad_utils.py
- src/D_part_generation/d_hard_gate.py
- src/D_part_generation/d_joint_library.py
- src/D_part_generation/d_preflight_planner.py

### agcad_experiments/

Assembly planning, experiment-level orchestration, and evaluation interfaces.

- src/agcad_experiments/__init__.py
- src/agcad_experiments/adapters.py
- src/agcad_experiments/errors.py
- src/agcad_experiments/evaluators/__init__.py
- src/agcad_experiments/evaluators/r5_named_step.py
- src/agcad_experiments/models.py
- src/agcad_experiments/operators/__init__.py
- src/agcad_experiments/operators/d_project_runner.py
- src/agcad_experiments/operators/legacy_full_resume.py
- src/agcad_experiments/operators/legacy_full_run.py
- src/agcad_experiments/operators/trusted_cad_worker.py
- src/agcad_experiments/stages/__init__.py
- src/agcad_experiments/stages/c_layout_gate.py
- src/agcad_experiments/stages/d2_execute.py
- src/agcad_experiments/stages/d2_full.py
- src/agcad_experiments/stages/legacy_full.py
- src/agcad_experiments/util.py

### c_layout/

Assembly layout representation, initialization, geometric constraint processing, and refinement.

- src/c_layout/__init__.py
- src/c_layout/constraint_graph.py
- src/c_layout/contact_faces_v1.py
- src/c_layout/feature_mating.py
- src/c_layout/initializer.py
- src/c_layout/optimizer.py
- src/c_layout/repair_loop.py
- src/c_layout/run_layout.py
- src/c_layout/semantic_adapter.py

### e_assembly/

Part assembly and geometric realization.

- src/e_assembly/__init__.py
- src/e_assembly/assemble.py

### geometric_solver/

Geometric relations and assembly-constraint solving.

- src/geometric_solver/__init__.py
- src/geometric_solver/hierarchical_solver.py
- src/geometric_solver/interface_constraints.py

### output_v4/

Requirement interpretation, design-state management, and specialist workflow coordination.

- src/output_v4/__init__.py
- src/output_v4/python_workflow/__init__.py
- src/output_v4/python_workflow/audit.py
- src/output_v4/python_workflow/cli.py
- src/output_v4/python_workflow/config.py
- src/output_v4/python_workflow/interface_design.py
- src/output_v4/python_workflow/knowledge.py
- src/output_v4/python_workflow/llm.py
- src/output_v4/python_workflow/prompts.py
- src/output_v4/python_workflow/state.py
- src/output_v4/python_workflow/utils.py
- src/output_v4/python_workflow/workflow.py

## Prompt assets

The prompt directory preserves the filename-level organization by workflow stage. The prompt asset files are organized as follows:

- assembly-intent/: 22 named assets
- assembly-realization-contract/: 7 named assets
- design-semantics/: 6 named assets
- geometric-realization/: 7 named assets
- global-supervisor/: 5 named assets
- interaction/: 14 named assets
- review-and-refinement/: 7 named assets
- unused/: 1 named assets

The repository includes 49 Python source module paths and 69 prompt asset paths. The prompt asset directory structure is provided for navigation and reference.
