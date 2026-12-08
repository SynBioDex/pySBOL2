from __future__ import annotations

from rdflib import URIRef

from .toplevel import TopLevel
from .constants import *
from .property import ReferencedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import ReferenceList


class ExperimentalData(TopLevel):
    def __init__(self, uri: str = URIRef('example'), version: str = VERSION_STRING) -> None:
        super().__init__(SBOL_EXPERIMENTAL_DATA, uri, version)


class Experiment(TopLevel):
    experimentalData: ReferenceList

    def __init__(self, uri: str = URIRef('example'), version: str = VERSION_STRING) -> None:
        super().__init__(SBOL_EXPERIMENT, uri, version)
        setattr(
            self, "experimentalData",
            ReferencedObject(
                self,
                SBOL_URI + '#experimentalData',
                SBOL_EXPERIMENTAL_DATA,
                '0',
                '*',
                [],
            ),
        )
