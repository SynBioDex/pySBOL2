from __future__ import annotations

from rdflib import URIRef

from .toplevel import TopLevel
from .constants import *
from .property import URIProperty, IntProperty, TextProperty


class Attachment(TopLevel):

    source: str | None
    format: str | None
    size: int | None
    hash: str | None

    def __init__(
        self,
        uri: str = URIRef('example'),
        *,
        type_uri: str = SBOL_ATTACHMENT,
        version: str = VERSION_STRING,
        source: str = '',
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "source", URIProperty(self, SBOL_SOURCE, '1', '1', [], source))
        setattr(self, "format", URIProperty(self, SBOL_URI + '#format', '0', '1', []))
        setattr(self, "size", IntProperty(self, SBOL_URI + '#size', '0', '1', []))
        setattr(self, "hash", TextProperty(self, SBOL_URI + '#hash', '0', '1', []))
