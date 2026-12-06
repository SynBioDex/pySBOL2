from __future__ import annotations

from .identified import Identified
from .constants import *
from rdflib import URIRef
from .property import URIProperty, ReferencedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import Reference


class MapsTo(Identified):

    local: Reference
    remote: Reference
    refinement: str | None

    def __init__(
        self,
        type_uri: str = SBOL_MAPS_TO,
        uri: str = URIRef('example'),
        local: str = '',
        remote: str = '',
        refinement: str = SBOL_REFINEMENT_VERIFY_IDENTICAL,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "local", ReferencedObject(self, SBOL_LOCAL, SBOL_COMPONENT, '1', '1', [], local))
        setattr(self, "remote", ReferencedObject(self, SBOL_REMOTE, SBOL_COMPONENT, '1', '1', [], remote))
        setattr(self, "refinement", URIProperty(self, SBOL_REFINEMENT, '1', '1', [], refinement))
