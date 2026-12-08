from __future__ import annotations

from rdflib import URIRef

from .toplevel import TopLevel
from .constants import *
from .property import URIProperty


class Implementation(TopLevel):

    built: str | None

    def __init__(
        self,
        uri: str = URIRef('example'),
        version: str = VERSION_STRING,
        *,
        type_uri: str = SBOL_IMPLEMENTATION,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "built", URIProperty(self, SBOL_URI + '#built', '0', '1', []))
