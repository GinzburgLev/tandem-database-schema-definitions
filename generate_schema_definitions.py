import json

from nomad.metainfo.util import metainfo_to_json_schema
from perovskite_solar_cell_database.schema_packages.tandem.schema import (
    PerovskiteTandemSolarCell,
)

obj = PerovskiteTandemSolarCell()

json_schema = metainfo_to_json_schema(
    m_def=obj.m_def,
    add_unit_value=False,
    add_section_subtypes=True,
    add_property_subtypes=True,
)

json_schema_with_units = metainfo_to_json_schema(
    m_def=obj.m_def,
    add_unit_value=True,
    add_section_subtypes=True,
    add_property_subtypes=True,
)

with open('perovskite_tandem_solar_cell_generated_schema.json', 'w') as f:
    json.dump(json_schema, f, indent=2)

with open('perovskite_tandem_solar_cell_generated_schema_values_with_units_as_sections.json', 'w') as f:
    json.dump(json_schema_with_units, f, indent=2)
