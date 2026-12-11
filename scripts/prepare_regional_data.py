"""Prepare the 2023 regional dataset from the saved ISTAT and Eurostat responses."""

import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path

# Setting project path
ROOT = Path(__file__).resolve().parents[1]
# Territories in the format (ISTAT code, Eurostat code, name)
# Trento and Bolzano are counted separately, and their combined region is not included twice
REGIONS = [
    ("ITC1", "ITC1", "Piemonte"), 
    ("ITC2", "ITC2", "Valle d'Aosta"),
    ("ITC3", "ITC3", "Liguria"), 
    ("ITC4", "ITC4", "Lombardia"),
    ("ITD1", "ITH1", "Bolzano/Bozen"), 
    ("ITD2", "ITH2", "Trento"),
    ("ITD3", "ITH3", "Veneto"), 
    ("ITD4", "ITH4", "Friuli-Venezia Giulia"),
    ("ITD5", "ITH5", "Emilia-Romagna"), 
    ("ITE1", "ITI1", "Toscana"),
    ("ITE2", "ITI2", "Umbria"), 
    ("ITE3", "ITI3", "Marche"),
    ("ITE4", "ITI4", "Lazio"), 
    ("ITF1", "ITF1", "Abruzzo"),
    ("ITF2", "ITF2", "Molise"), 
    ("ITF3", "ITF3", "Campania"),
    ("ITF4", "ITF4", "Puglia"), 
    ("ITF5", "ITF5", "Basilicata"),
    ("ITF6", "ITF6", "Calabria"), 
    ("ITG1", "ITG1", "Sicilia"),
    ("ITG2", "ITG2", "Sardegna"),
]


def local_name(element):
    # Delete the XML namespace up to the last } and keep the tag name.
    return element.tag.rsplit("}", 1)[-1]


def read_enterprises():
    root = ET.parse(ROOT / "data/raw/istat_asia_retail.xml").getroot()

    # Here we will store the number of enterprises and their status for each territory and size class
    values = {}

    # Find all Series elements in the XML tree. Each Series describes a set of observations
    for series in (element for element in root.iter() if local_name(element) == "Series"):
        # SeriesKey stores the characteristics of the series, such as territory and firm size
        key = next((child for child in series if local_name(child) == "SeriesKey"), None)
        if key is None:
            continue

        # Convert XML attributes id and value into a dictionary of "characteristic name: code".
        dims = {item.get("id"): item.get("value") for item in key}
        # for exmaple, for Lombardia it will be 
        # {
        # "REF_AREA": "ITC4", 
        # "PERS_EMPL_SIZE_CLASS": "W0_9"
        # "ECONOMIC_ACTIVITY_NACE_2007": "47"....}


        for obs in (child for child in series if local_name(child) == "Obs"):
            # Collect the values of the immediate child elements of the observation.
            fields = {local_name(child): child.get("value") for child in obs}

            if fields.get("ObsDimension") == "2023":
                # collecting additional attributes of the observation, including possible status.
                flags = {item.get("id"): item.get("value") for item in obs.iter() if local_name(item) == "Value"}
                #keys - territory and size; values - number of enterprises and status.
                values[(dims["REF_AREA"], 
                        dims["PERS_EMPL_SIZE_CLASS"])] = (
                            fields.get("ObsValue"), 
                            flags.get("OBS_STATUS", ""))
            # For exmaple for lombardia and small enterprises it will be
            # values[("ITC4", "W0_9")] = ("65851", "")
            # values[("ITC4", "TOTAL")] = ("68308", "")
    return values


def main():
    enterprises = read_enterprises()
    # read saved Eurostat response and convert JSON to Python objects.
    gdp = json.loads((ROOT / "data/raw/eurostat_regional_gdp_2023.json").read_text())

    # territory codes are stored in gdp["dimension"]["geo"]["category"]["index"] as a dictionary.
    geo_index = gdp["dimension"]["geo"]["category"]["index"]
    rows = []
    for istat_code, eurostat_code, name in REGIONS:
        # getting a tuple (value, status) for the key (istat_code, "W0_9"), defaulting to (None, "") if not found.
        small, small_status = enterprises.get((istat_code, "W0_9"), (None, ""))
        total, total_status = enterprises.get((istat_code, "TOTAL"), (None, ""))

        index = str(geo_index[eurostat_code])
        gdp_value = gdp["value"].get(index)  # Find the GDP value for the Eurostat code
        if not small or not total or gdp_value is None or float(total) <= 0:
            raise ValueError(f"Missing or invalid 2023 data for {name}")

        # add the original values, the calculated share in percent, and the status codes
        rows.append([name, istat_code, eurostat_code, 2023, small, total,
                     round(100 * float(small) / float(total), 4), small_status,
                     total_status, gdp_value, gdp.get("status", {}).get(index, "")])

    # sys processing for files
    output = ROOT / "data/processed/italian_retail_regions_2023.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["territory", "istat_code", "eurostat_code", "year", "enterprises_0_9",
                         "enterprises_total", "share_0_9_pct", "small_status", "total_status",
                         "gdp_eur_per_capita", "gdp_status"])
        writer.writerows(rows)
    print(f"Wrote {len(rows)} territories to {output}")  # printing the statuus


if __name__ == "__main__":
    main()
