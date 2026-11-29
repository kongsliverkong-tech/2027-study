from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path


REQUIRED_TAGS = {"FileHeader", "Entities", "Storyboard", "SimulationTimeCondition"}


def validate_xosc(path: Path) -> dict[str, object]:
    root = ET.parse(path).getroot()
    names = {element.tag for element in root.iter()}
    missing = sorted(REQUIRED_TAGS - names)
    entities = [item.attrib.get("name") for item in root.findall("./Entities/ScenarioObject")]
    if root.tag != "OpenSCENARIO":
        missing.append("OpenSCENARIO root")
    if not {"Ego", "Lead"}.issubset(set(entities)):
        missing.append("Ego and Lead entities")
    return {"path": str(path), "valid_structure": not missing, "missing": missing, "entities": entities}


def main() -> None:
    parser = argparse.ArgumentParser(description="Perform a lightweight OpenSCENARIO structure check.")
    parser.add_argument("scenario", type=Path)
    args = parser.parse_args()
    result = validate_xosc(args.scenario)
    print(result)
    if not result["valid_structure"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
