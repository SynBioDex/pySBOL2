from __future__ import annotations

from rdflib import URIRef

from .toplevel import TopLevel
from .constants import *
from .property import URIProperty

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import URIList


class Collection(TopLevel):

    members: URIList

    def __init__(
        self,
        uri: str = URIRef('example'),
        version: str = VERSION_STRING,
        *,
        type_uri: str = SBOL_COLLECTION,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "members", URIProperty(self, SBOL_MEMBERS, '0', '*', []))
