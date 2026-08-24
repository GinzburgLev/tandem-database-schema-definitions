# Tandem Solar Cells Database generated schema definitions

This is a repository with a generator of [JSON Schema](https://json-schema.org/) definitions from Tandem Solar Cell Database. The schema definitions are generated from the code of the corresponding [NOMAD plugin](https://github.com/FAIRmat-NFDI/nomad-perovskite-solar-cells-database) using built-in tools of nomad-lab.

`perovskite_tandem_solar_cell_generated_schema.json` contains the generated schemas including all used subsection and NOMAD basesections.

`perovskite_tandem_solar_cell_generated_schema_values_with_units_as_sections.json` contains the same information, but the values with units are recorded as a subsection instead of a quantity with units.

You can download a relevant JSON Schema, or you can generate your own files for a selected version of the perovskite plugin and nomad-lab (latest by default).

In order to generate the schema definitions files:

- clone the repository locally with 'git clone`
- update `pyproject.toml` so that the dependencies point at the selected versions of the plugin and nomad-lab
- regenerate `uv.lock` file with `uv lock` (requires [uv](https://docs.astral.sh/uv/getting-started/installation/))
- install the dependencies into the local environment `uv sync`
- run the script `uv run python generate_schema_definitions.py`