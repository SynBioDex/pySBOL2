from __future__ import annotations

from rdflib import URIRef

from . import validation
from .constants import *
from .identified import Identified
from .property import DateTimeProperty
from .property import OwnedObject
from .property import ReferencedObject
from .property import URIProperty
from .toplevel import TopLevel

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from ._typing import OwnedCollection, Reference, ReferenceList, URIList
    from .object import SBOLObject
    from collections.abc import Iterable
    from datetime import datetime


class Association(Identified):
    # The agent property is REQUIRED and MUST contain a URI
    # that refers to an Agent object.
    agent: Reference
    roles: URIList
    plan: Reference

    agent = None

    # The role property is REQUIRED and MUST contain a URI that refers
    # to a particular term describing the usage of the agent.
    _roles = None

    # The plan property is OPTIONAL and contains a URI that refers to a Plan.
    plan = None

    def __init__(
        self,
        uri: str = URIRef('example'),
        agent: str | SBOLObject | None = None,
        role: str | Iterable[str] | None = None,
        version: str = VERSION_STRING,
        type_uri: str = PROVO_ASSOCIATION,
    ) -> None:
        """Constructor.

        :param uri: A full URI including a scheme, namespace, and identifier.
        If SBOLCompliance configuration is enabled, then this argument is
        simply the displayId for the new object
        and a full URI will automatically be constructed.
        :param agent:
        :param role:
        :param version:
        :param type_uri: The RDF type for an extension class
        derived from this one.
        """
        super().__init__(type_uri, uri, version)
        setattr(self, "agent", ReferencedObject(self, PROVO_AGENT_PROPERTY, PROVO_AGENT, '1', '1', [], agent))
        setattr(self, "roles", URIProperty(self, PROVO_HAD_ROLE, '1', '*', [], role))
        setattr(self, "plan", ReferencedObject(self, PROVO_HAD_PLAN, PROVO_PLAN, '0', '1', []))

    def addRole(self, new_role: str) -> None:
        val = self.roles
        val.append(new_role)
        self.roles = val

    def removeRole(self, index: int = 0) -> None:
        val = self.roles
        del val[index]
        self.roles = val


class Usage(Identified):
    # The entity property is REQUIRED and MUST contain a URI
    # which MAY refer to an SBOL Identified object.
    entity: str | None
    roles: URIList

    _entity = None

    # The role property is REQUIRED and MAY contain a URI
    # that refers to a particular term describing
    # the usage of an entity referenced by the entity property.
    _roles = None

    def __init__(
        self,
        uri: str = URIRef('example'),
        entity: str | None = None,
        role: str | Iterable[str] | None = None,
        version: str = VERSION_STRING,
        type_uri: str = PROVO_USAGE,
    ) -> None:
        """Constructor.

        :param uri: A full URI including a scheme, namespace, and identifier.
        If SBOLCompliance configuration is enabled, then this argument is
        simply the displayId for the new object
        and a full URI will automatically be constructed.
        :param entity:
        :param role:
        :param version:
        :param type: The RDF type for an extension class derived from this one.
        """
        super().__init__(type_uri, uri, version)
        setattr(self, "entity", URIProperty(self, PROVO_ENTITY, '1', '1', [], entity))
        setattr(self, "roles", URIProperty(self, PROVO_HAD_ROLE, '1', '*', [], role))

    def addRole(self, new_role: str) -> None:
        val = self.roles
        val.append(new_role)
        self.roles = val

    def removeRole(self, index: int = 0) -> None:
        val = self.roles
        del val[index]
        self.roles = val


class Agent(TopLevel):
    """Examples of agents are person, organisation or software.
    These agents should be annotated with additional information,
    such as software version needed to be able to run the same software again.
    """
    def __init__(
        self,
        uri: str = URIRef('example'),
        version: str = VERSION_STRING,
        type_uri: str = PROVO_AGENT,
    ) -> None:
        """Constructor.

        :param uri: A full URI including a scheme, namespace, and identifier.
        If SBOLCompliance configuration is enabled, then this argument is
        simply the displayId for the new object
        and a full URI will automatically be constructed.
        :param version:
        """
        super().__init__(type_uri, uri, version)


class Plan(TopLevel):
    def __init__(
        self,
        uri: str = URIRef('example'),
        version: str = VERSION_STRING,
        type_uri: str = PROVO_PLAN,
    ) -> None:
        """Constructor.

        :param uri: A full URI including a scheme, namespace, and identifier.
        If SBOLCompliance configuration is enabled, then this argument is
        simply the displayId for the new object
        and a full URI will automatically be constructed.
        :param version:
        """
        super().__init__(type_uri, uri, version)


class Activity(TopLevel):
    """A generated Entity is linked through a wasGeneratedBy
    relationship to an Activity, which is used to describe how different Agents
     and other entities were used. An Activity is linked through a
    a qualifiedAssociation to Associations, to describe the role of agents,
    and is linked through qualifiedUsage to Usages to describe the role
    of other entities used as part of the activity. Moreover,
    each Activity includes optional startedAtTime and endedAtTime properties.
    When using Activity to capture how an entity was derived,
    it is expected that any additional information needed
    will be attached as annotations. This may include
    software settings or textual notes. Activities can also be
    linked together using the wasInformedBy relationship
    to provide dependency without explicitly specifying start and end times.
    """

    plan: Plan | None
    agent: Reference
    types: str | None
    startedAtTime: datetime | None
    endedAtTime: datetime | None
    wasInformedBy: ReferenceList
    usages: OwnedCollection[Usage]
    associations: OwnedCollection[Association]
    associated: Identified | None

    _startedAtTime = None

    # The endedAtTime property is OPTIONAL and contains a dateTime
    # (see section Section 12.7) value, indicating when the activity ended.
    _endedAtTime = None

    # The wasInformedBy property is OPTIONAL and contains a
    # URI of another activity.
    wasInformedBy = None

    # The qualifiedAssociation property is OPTIONAL and MAY
    # contain a set of URIs that refers to Association.
    associated = None

    # The qualifiedUsage property is OPTIONAL and MAY
    # contain a set of URIs that refers to Usage objects.
    usages = None

    # An Agent object may be specified here, and it will be
    # synced with the Association::agent property.
    agent = None

    # A Plan object may be specified here, and it will be
    # synced with the Association::plan property.
    plan = None

    def __init__(
        self,
        uri: str = URIRef('example'),
        action_type: str = '',
        version: str = VERSION_STRING,
        type_uri: str = PROVO_ACTIVITY,
    ) -> None:
        """Constructor

        :param uri: A full URI including a scheme, namespace, and identifier.
        If SBOLCompliance configuration is enabled, then this argument is
        simply the displayId for the new object
        and a full URI will automatically be constructed.
        :param action_type:
        :param version:
        :param type_uri: The RDF type for an extension class
        derived from this one.
        """
        super().__init__(type_uri, uri, version)
        setattr(self, "plan", OwnedObject(self, PROVO_PLAN, Plan, '0', '1', [validation.libsbol_rule_22]))
        setattr(
            self, "agent", ReferencedObject(self, PROVO_AGENT, Agent, '0', '1', [validation.libsbol_rule_22]),
        )
        setattr(self, "types", URIProperty(self, SBOL_TYPES, '0', '1', []))
        setattr(self, "startedAtTime", DateTimeProperty(self, PROVO_STARTED_AT_TIME, '0', '1', []))
        setattr(self, "endedAtTime", DateTimeProperty(self, PROVO_ENDED_AT_TIME, '0', '1', []))
        setattr(
            self, "wasInformedBy", ReferencedObject(self, PROVO_WAS_INFORMED_BY, PROVO_ACTIVITY, '0', '*', []),
        )
        setattr(self, "usages", OwnedObject(self, PROVO_QUALIFIED_USAGE, Usage, '0', '*', []))
        setattr(
            self, "associations", OwnedObject(self, PROVO_QUALIFIED_ASSOCIATION, Association, '0', '*', []),
        )
