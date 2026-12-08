from __future__ import annotations

from .constants import *
from .identified import Identified
from .location import OwnedLocation
from .property import OwnedObject, URIProperty, ReferencedObject

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import Reference, URIList


class SequenceAnnotation(Identified):

    component: Reference
    locations: OwnedLocation
    roles: URIList

    def __init__(self, uri: str = 'example', version: str = VERSION_STRING) -> None:
        """Construct a SequenceAnnotation
        :param uri: A full URI including a scheme, namespace, and identifier.
        If SBOLCompliance configuration is enabled, then this argument
        is simply the displayId for the new object and a full URI
        will automatically be constructed.
        :param version: An arbitrary version string.
        If SBOLCompliance is enabled, this should be a Maven version string
        of the form "major.minor.patch".
        """
        super().__init__(SBOL_SEQUENCE_ANNOTATION, uri, version)
        setattr(
            self, "component", ReferencedObject(self, SBOL_COMPONENT_PROPERTY, SBOL_COMPONENT, '0', '1', None),
        )
        setattr(self, "locations", OwnedLocation(self, SBOL_LOCATIONS, '0', '*', []))
        setattr(self, "roles", URIProperty(self, SBOL_ROLES, '0', '*', []))

    def addRole(self, new_role: str) -> None:
        val = self.roles
        val.append(new_role)
        self.roles = val

    def removeRole(self, index: int = 0) -> None:
        val = self.roles
        del val[index]
        self.roles = val

    def precedes(self, comparand: SequenceAnnotation) -> None:
        """Tests if the comparand SequenceAnnotation precedes this one
        according to base coordinates

        :param comparand: Another SequenceAnnotation
        :return: true or false
        """
        raise NotImplementedError("Not yet implemented")

    def follows(self, comparand: SequenceAnnotation) -> None:
        """Tests if the comparand SequenceAnnotation follows this one
        according to base coordinates

        :param comparand: Another SequenceAnnotation
        :return: true or false
        """
        raise NotImplementedError("Not yet implemented")

    def contains(self, comparand: SequenceAnnotation) -> None:
        """Tests if the comparand SequenceAnnotation is contained within
        the same start and end base coordinates as this one.
        This is mutually exclusive with overlaps.

        :param comparand: Another SequenceAnnotation
        :return: true or false
        """
        raise NotImplementedError("Not yet implemented")

    def overlaps(self, comparand: SequenceAnnotation) -> None:
        """Tests if the comparand SequenceAnnotation overlaps with this one
        in the primary sequence

        :param comparand: Another SequenceAnnotation
        :return: true or false
        """
        raise NotImplementedError("Not yet implemented")

    def extract(self, start_reference: int = 1) -> None:
        """Convert a SequenceAnnotation to a subcomponent

        :param start_reference:
        :return: A ComponentDefinition representing the subcomponent
        """
        raise NotImplementedError("Not yet implemented")

    def length(self) -> None:
        """

        :return: The length of a SequenceAnnotation in base coordinates.
        """
        raise NotImplementedError("Not yet implemented")
