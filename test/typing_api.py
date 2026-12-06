"""Static contract for the shipped pySBOL2 type information."""

from collections.abc import ValuesView
from typing import assert_type

import sbol2


def check_document(document: sbol2.Document) -> None:
    assert_type(document.SBOLObjects.values(), ValuesView[sbol2.SBOLObject])
    for record in document.SBOLObjects.values():
        assert_type(record.identity, str)

    assert_type(document.find("https://example.org/part"), sbol2.SBOLObject | None)
    definition = document.componentDefinitions.create("part")
    assert_type(definition, sbol2.ComponentDefinition)
    assert_type(list(document.componentDefinitions), list[sbol2.ComponentDefinition])
    assert_type(definition.displayId, str | None)
    reference = definition.components.create("reference")
    assert_type(reference, sbol2.Component)
    reference.definition = definition
    assert_type(reference.definition, str | None)
    definition.components = [reference]
    assert_type(definition.components[0], sbol2.Component)
    definition.roles = "http://identifiers.org/so/SO:0000001"
    assert_type(definition.roles, list[str])


def check_provenance(document: sbol2.Document) -> None:
    activity = document.activities.create("record")
    assert_type(activity, sbol2.Activity)
    assert_type(activity.types, str | None)
    usage = activity.usages.create("input")
    assert_type(usage, sbol2.Usage)
    assert_type(usage.entity, str | None)
    implementation = document.implementations.create("implementation")
    assert_type(implementation.built, str | None)
    implementation.wasGeneratedBy = [activity]
    assert_type(implementation.wasGeneratedBy, list[str])
