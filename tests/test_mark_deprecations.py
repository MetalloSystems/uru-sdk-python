import importlib.util
import json
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "mark_deprecations.py"
_spec = importlib.util.spec_from_file_location("mark_deprecations", SCRIPT)
mark_deprecations = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mark_deprecations)


def test_a_deprecated_operation_is_marked():
    spec = {"paths": {"/a": {"get": {"deprecated": True, "description": "Lists a."}}}}
    marked = mark_deprecations.mark(spec)
    assert marked["paths"]["/a"]["get"]["description"] == "Deprecated. Lists a."


def test_a_deprecated_property_and_parameter_are_marked():
    spec = {
        "components": {"schemas": {"T": {"properties": {"old": {"deprecated": True, "description": "The old one."}}}}},
        "paths": {"/a": {"get": {"parameters": [{"name": "p", "deprecated": True, "description": "A parameter."}]}}},
    }
    marked = mark_deprecations.mark(spec)
    assert marked["components"]["schemas"]["T"]["properties"]["old"]["description"] == "Deprecated. The old one."
    assert marked["paths"]["/a"]["get"]["parameters"][0]["description"] == "Deprecated. A parameter."


def test_a_deprecated_thing_without_a_description_gets_just_the_marker():
    spec = {"paths": {"/a": {"get": {"deprecated": True}}}}
    assert mark_deprecations.mark(spec)["paths"]["/a"]["get"]["description"] == "Deprecated."


def test_what_is_not_deprecated_is_left_alone():
    spec = {"paths": {"/a": {"get": {"description": "Lists a."}, "put": {"deprecated": False, "description": "Puts a."}}}}
    before = json.dumps(spec)
    assert json.dumps(mark_deprecations.mark(spec)) == before


def test_marking_twice_marks_once():
    spec = {"paths": {"/a": {"get": {"deprecated": True, "description": "Lists a."}}}}
    mark_deprecations.mark(spec)
    assert mark_deprecations.mark(spec)["paths"]["/a"]["get"]["description"] == "Deprecated. Lists a."


def test_main_writes_the_marked_spec_and_leaves_the_original(tmp_path):
    original = tmp_path / "in.json"
    original.write_text(json.dumps({"paths": {"/a": {"get": {"deprecated": True, "description": "x"}}}}))
    marked = tmp_path / "out.json"
    mark_deprecations.main(["mark_deprecations.py", str(original), str(marked)])
    assert json.loads(marked.read_text())["paths"]["/a"]["get"]["description"] == "Deprecated. x"
    assert json.loads(original.read_text())["paths"]["/a"]["get"]["description"] == "x"
