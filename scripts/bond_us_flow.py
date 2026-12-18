import os

from dataflows import Flow, validate, load, set_type, update_resource, add_metadata, dump_to_path


def readme(fpath='README.md'):
    if os.path.exists(fpath):
        return open(fpath).read()


bond_us = Flow(
    add_metadata(
        name="bond-yields-us-10y",
        title="US 10-year Treasury bond yields",
        description='Monthly nominal US Treasury yields at 10-year constant maturity, in percent per year, from the Federal Reserve H.15 release. History starts in April 1953.',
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
    load(
        load_source='http://www.federalreserve.gov/datadownload/Output.aspx?rel=H15&series=0809abf197c17f1ff0b2180fe7015cc3&lastObs=&from=&to=&filetype=csv&label=include&layout=seriescolumn',
        skip_rows=[i+1 for i in range(6)],
        headers=['Date', 'Rate'],
        format='csv',
        name='monthly'
    ),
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
