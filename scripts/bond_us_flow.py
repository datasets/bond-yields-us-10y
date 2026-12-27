import io
import os
import xml.etree.ElementTree as ET
import zipfile

import requests
from dataflows import Flow, validate, set_type, update_resource, add_metadata, dump_to_path


URL = "https://www.federalreserve.gov/releases/h15/data/FRB_h15_xml.zip"
HEADERS = {"User-Agent": "DataHub (+https://datahub.io)"}


def fed_series(name):
    """One H.15 series as [(YYYY-MM, value)], from the XML zip on the Fed's release page.
    (The Fed retires the old Data Download Program links on 31 March 2027.)"""
    response = requests.get(URL, headers=HEADERS, timeout=120)
    response.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(response.content))
    rows = []
    for _, e in ET.iterparse(z.open("H15_data.xml")):
        if e.tag.endswith("}Series"):
            if e.get("SERIES_NAME") == name:
                rows = [(o.get("TIME_PERIOD")[:7], "ND" if o.get("OBS_STATUS") == "ND" else o.get("OBS_VALUE")) for o in e if o.tag.endswith("}Obs")]
            e.clear()
    if not rows:
        raise ValueError(f"series {name} not in the Fed's file")
    return rows


def readme(fpath='README.md'):
    if os.path.exists(fpath):
        return open(fpath).read()


bond_us = Flow(
    add_metadata(
        name="bond-yields-us-10y",
        title="US 10-year Treasury bond yields",
        description='In 1981 the US government paid 15.3% a year to borrow for ten years; in 2020 it paid 0.6%. Monthly 10-year Treasury yields since April 1953, in percent per year, from the Federal Reserve.',
        upkeep={"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/actions.yml"},
        status="monitored",
        version="0.2.0",
        sources=[
            {
              "name": "Federal Reserve (Release H.15)",
              "path": "https://www.federalreserve.gov/releases/h15/",
              "title": "Federal Reserve (Release H.15)"
            }
        ],
        licenses=[
            {
              "id": "odc-pddl",
              "path": "https://opendatacommons.org/licenses/pddl/1-0/",
              "title": "Open Data Commons Public Domain Dedication and License v1.0",
              'name': "PDDL-1.0"
            }
        ],
        views=[{"name": "graph", "resources": ["monthly"], "title": "The US 10-year Treasury yield has climbed from 0.6% in 2020 to 5%", "description": "Monthly yield, 1953 to 2026; the 1981 peak was 15%.", "specType": "vega-lite", "spec": {"$schema": "https://vega.github.io/schema/vega-lite/v5.json", "width": "container", "height": 340, "mark": {"type": "line", "color": "#1d4ed8", "strokeWidth": 1.8}, "encoding": {"x": {"field": "Date", "type": "temporal", "axis": {"title": None, "format": "%Y"}}, "y": {"field": "Rate", "type": "quantitative", "axis": {"title": "Yield, % a year"}}}}}],
        readme=readme(),
        collection="economic-data"
    ),
    ({'Date': d, 'Rate': v} for d, v in fed_series('RIFLGFCY10_N.M')),
    update_resource(-1, name='monthly'),
    set_type('Date', type='date', format='%Y-%m', description='Observation month, stored as the first day of the month (YYYY-MM-01).'),
    set_type('Rate', type='number', description='Percent per year'),
    update_resource('monthly', **{'path':'data/monthly.csv', 'dpp:streaming': True}),
    validate(),
    dump_to_path()
)


def flow(parameters, datapackage, resources, stats):
    return bond_us


if __name__ == '__main__':
    bond_us.process()
