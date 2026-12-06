from __future__ import annotations

from .identified import Identified
from .toplevel import TopLevel
from .constants import *
from rdflib import URIRef
from .property import ReferencedObject, URIProperty, OwnedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import OwnedCollection, Reference, ReferenceList


class VariableComponent(Identified):

    variable: Reference
    repeat: str | None
    variants: ReferenceList
    variantCollections: ReferenceList
    variantDerivations: ReferenceList

    def __init__(
        self,
        type_uri: str = SBOL_VARIABLE_COMPONENT,
        uri: str = URIRef('example'),
        repeat: str = 'http://sbols.org/v2#one',
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "variable", ReferencedObject(self, SBOL_VARIABLE, SBOL_COMPONENT, '0', '1', []))
        setattr(self, "repeat", URIProperty(self, SBOL_OPERATOR, '1', '1', [], repeat))
        setattr(
            self, "variants", ReferencedObject(self, SBOL_VARIANTS, SBOL_COMPONENT_DEFINITION, '0', '*', []),
        )
        setattr(
            self, "variantCollections", ReferencedObject(self, SBOL_VARIANT_COLLECTIONS, SBOL_COLLECTION, '0', '*', []),
        )
        setattr(
            self, "variantDerivations",
            ReferencedObject(
                self,
                SBOL_VARIANT_DERIVATIONS,
                SBOL_COMBINATORIAL_DERIVATION,
                '0',
                '*',
                [],
            ),
        )


class CombinatorialDerivation(TopLevel):

    strategy: str | None
    masterTemplate: Reference
    variableComponents: OwnedCollection[VariableComponent]

    def __init__(
        self,
        type_uri: str = SBOL_COMBINATORIAL_DERIVATION,
        uri: str = URIRef('example'),
        _: str = 'http://sbols.org/v2#enumerate',
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri, uri, version)
        # TODO in original source, it doesn't look like strategy is used
        setattr(self, "strategy", URIProperty(self, SBOL_STRATEGY, '1', '1', []))
        setattr(
            self, "masterTemplate", ReferencedObject(self, SBOL_TEMPLATE, SBOL_COMBINATORIAL_DERIVATION, '0', '1', []),
        )
        setattr(
            self, "variableComponents", OwnedObject(self, SBOL_VARIABLE_COMPONENTS, VariableComponent, '0', '*', []),
        )
