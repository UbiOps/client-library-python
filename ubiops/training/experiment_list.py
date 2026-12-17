# coding: utf-8

"""
UbiOps

Client Library to interact with the UbiOps API.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ubiops.models.deployment_version_list import DeploymentVersionList

if TYPE_CHECKING:
    import datetime


class ExperimentList(DeploymentVersionList):
    openapi_types: dict[str, str] = {
        "id": "str",
        "name": "str",
        "environment_name": "str",
        "environment_tag": "str",
        "status": "str",
        "active_revision": "str",
        "latest_revision": "str",
        "instance_type": "str",
        "labels": "dict(str, str)",
        "creation_date": "datetime",
        "last_updated": "datetime",
    }

    attribute_map: dict[str, str] = {
        "id": "id",
        "name": "name",
        "environment_name": "environment_name",
        "environment_tag": "environment_tag",
        "status": "status",
        "active_revision": "active_revision",
        "latest_revision": "latest_revision",
        "instance_type": "instance_type",
        "labels": "labels",
        "creation_date": "creation_date",
        "last_updated": "last_updated",
    }

    def __init__(
        self,
        id: str | None = None,
        name: str | None = None,
        environment_name: str | None = None,
        environment_tag: str | None = None,
        status: str | None = None,
        active_revision: str | None = None,
        latest_revision: str | None = None,
        instance_type: str | None = None,
        labels: dict[str, str] | None = None,
        creation_date: datetime.datetime | str | None = None,
        last_updated: datetime.datetime | str | None = None,
        **kwargs: Any,
    ) -> None:
        """
        ExperimentList
        """

        kwargs.pop("version", None)  # To make sure we don't pass the version twice

        super().__init__(
            id=id,
            version=name,  # Convert name to version
            environment_name=environment_name,
            environment_tag=environment_tag,
            status=status,
            active_revision=active_revision,
            latest_revision=latest_revision,
            instance_type=instance_type,
            labels=labels,
            creation_date=creation_date,
            last_updated=last_updated,
            **kwargs,
        )

        self._name: Any = None

        self.name = name

    @property
    def name(self) -> str:
        """
        Gets the name of this ExperimentList

        :return: The name of this ExperimentList
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name: str | None) -> None:
        """
        Sets the name of this ExperimentList

        :param name: The name of this ExperimentList
        :type: str
        """
        if self.client_side_validation and name is None:
            raise ValueError("Invalid value for `name`, must not be `None`")
        if self.client_side_validation and (name is not None and not isinstance(name, str)):
            raise ValueError("Parameter `name` must be a string")

        if self.client_side_validation and (name is not None and len(name) < 1):
            raise ValueError("Invalid value for `name`, length must be greater than or equal to `1`")

        self._name = name
