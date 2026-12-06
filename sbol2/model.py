from __future__ import annotations

from rdflib import URIRef

from .toplevel import TopLevel
from .property import URIProperty
from .constants import *


class Model(TopLevel):
    source: str | None
    language: str | None
    framework: str | None

    def __init__(
        self,
        type_uri: str = SBOL_MODEL,
        uri: str = URIRef('example'),
        source: str = '',
        language: str = EDAM_SBML,
        framework: str = SBO_CONTINUOUS,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "source", URIProperty(self, SBOL_SOURCE, '0', '1', [], source))
        setattr(self, "language", URIProperty(self, SBOL_LANGUAGE, '0', '1', [], language))
        setattr(self, "framework", URIProperty(self, SBOL_FRAMEWORK, '0', '1', [], framework))
