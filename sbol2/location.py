from __future__ import annotations

from .identified import Identified
from .constants import *
from .property import IntProperty
from .property import OwnedObject
from .property import ReferencedObject
from .property import URIProperty
from rdflib import URIRef

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import Reference
    from .object import SBOLObject
    from collections.abc import Callable, Iterable


class Location(Identified):
    """The Location class specifies the strand orientation of a Component."""

    orientation: str | None
    sequence: Reference

    def __init__(
        self,
        uri: str = URIRef('example'),
        orientation: str = SBOL_ORIENTATION_INLINE,
        *,
        type_uri: str = SBOL_LOCATION,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(type_uri=type_uri, uri=uri, version=version)
        setattr(self, "orientation", URIProperty(self, SBOL_ORIENTATION, '1', '1', [], orientation))
        setattr(self, "sequence", ReferencedObject(self, SBOL_SEQUENCE_PROPERTY, SBOL_SEQUENCE, '0', '1', []))


class Range(Location):
    """A Range object specifies a region via discrete,
    inclusive start and end positions that correspond to indices
    for characters in the elements String of a Sequence.
    Note that the index of the first location is 1,
    as is typical practice in biology, rather than 0,
    as is typical practice in computer science."""

    start: int | None
    end: int | None

    def __init__(
        self,
        uri: str = URIRef('example'),
        start: int = 1,
        end: int = 2,
        *,
        type_uri: str = SBOL_RANGE,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(uri=uri, type_uri=type_uri, version=version)
        setattr(self, "start", IntProperty(self, SBOL_START, '0', '1', None, start))
        setattr(self, "end", IntProperty(self, SBOL_END, '0', '1', None, end))

    def precedes(self, comparand: Range) -> int:
        if self.end < comparand.start:
            return comparand.start - self.end
        else:
            return 0

    def follows(self, comparand: Range) -> int:
        if self.start > comparand.end:
            return comparand.end - self.start
        else:
            return 0

    def adjoins(self, comparand: Range) -> int:
        if comparand.end + 1 == self.start:
            return 1
        if self.end + 1 == comparand.start:
            return 1
        return 0

    def contains(self, comparand: Range) -> int:
        if self.start <= comparand.start and self.end >= comparand.end:
            return comparand.length()
        else:
            return 0

    def overlaps(self, comparand: Range) -> int:
        if self.start == comparand.start and self.end == comparand.end:
            return 0
        elif self.start < comparand.start and self.end < comparand.end \
                and self.end >= comparand.start:
            return self.end - comparand.start + 1
        elif self.start > comparand.start and self.end > comparand.end \
                and self.start <= comparand.end:
            return comparand.end - self.start + 1
        elif comparand.contains(self):
            return comparand.contains(self)
        else:
            return 0

    def length(self) -> int:
        return self.end + 1 - self.start


class Cut(Location):
    """The Cut class specifies a location between
    two coordinates of a Sequence's elements."""

    at: int | None

    def __init__(
        self,
        uri: str = URIRef('example'),
        at: int = 0,
        *,
        type_uri: str = SBOL_CUT,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(uri=uri, type_uri=type_uri, version=version)
        setattr(self, "at", IntProperty(self, SBOL_AT, '1', '1', [], at))


class GenericLocation(Location):
    """the GenericLocation class is included as a starting point
    for specifying regions on Sequence objects with
    encoding properties other than IUPAC and potentially nonlinear structure.
    This class can also be used to set the orientation of a SequenceAnnotation
    and any associated Component when their parent ComponentDefinition is
    a partial design that lacks a Sequence."""
    def __init__(
        self,
        uri: str = URIRef('example'),
        *,
        type_uri: str = SBOL_GENERIC_LOCATION,
        version: str = VERSION_STRING,
    ) -> None:
        super().__init__(uri=uri, type_uri=type_uri, version=version)


class OwnedLocation(OwnedObject[Location]):
    def __init__(
        self,
        property_owner: SBOLObject | None,
        sbol_uri: str,
        lower_bound: str | float,
        upper_bound: str | float,
        validation_rules: Iterable[Callable[[SBOLObject, object], None]] = None,
        first_object: Location | None = None,
    ) -> None:
        """Initialize a container and optionally put the first object in it.
        If validation rules are specified, they will be checked upon initialization.

        builder is a function that takes a single argument, a string,
        and constructs an object of appropriate type for this
        OwnedObject instance. For instance, if this OwnedObject is
        intended to hold ComponentDefinitions, then the builder should
        return an object of type ComponentDefinition.

        """
        super().__init__(property_owner, sbol_uri, Location, lower_bound, upper_bound,
                         validation_rules, first_object)

    def createRange(self, uri: str = URIRef('example')) -> Range:
        return self.create(uri, Range)

    def createCut(self, uri: str = URIRef('example')) -> Cut:
        return self.create(uri, Cut)

    def createGenericLocation(self, uri: str = URIRef('example')) -> GenericLocation:
        return self.create(uri, GenericLocation)

    def getRange(self, uri: str = '') -> Range:
        range = self.get(uri)
        if isinstance(range, Range):
            return range
        raise TypeError('Found object is not of type Range')

    def getCut(self, uri: str = '') -> Cut:
        cut = self.get(uri)
        if isinstance(cut, Cut):
            return cut
        raise TypeError('Found object is not of type Cut')
