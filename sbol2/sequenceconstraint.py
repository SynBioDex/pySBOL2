from __future__ import annotations

from .constants import *
from .identified import Identified
from rdflib import URIRef
from .property import URIProperty, ReferencedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import Reference


class SequenceConstraint(Identified):

    subject: Reference
    object: Reference
    restriction: str | None

    def __init__(
        self,
        type_uri: str = SBOL_SEQUENCE_CONSTRAINT,
        uri: str = URIRef('example'),
        subject: str = '',
        obj: str = '',
        restriction: str = SBOL_RESTRICTION_PRECEDES,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri, uri, version)
        setattr(self, "subject", ReferencedObject(self, SBOL_SUBJECT, SBOL_COMPONENT, '1', '1', [], subject))
        setattr(self, "object", ReferencedObject(self, SBOL_OBJECT, SBOL_COMPONENT, '1', '1', [], obj))
        setattr(self, "restriction", URIProperty(self, SBOL_RESTRICTION, '1', '1', [], restriction))
