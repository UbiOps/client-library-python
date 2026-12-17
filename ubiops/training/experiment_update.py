# coding: utf-8

"""
UbiOps

Client Library to interact with the UbiOps API.
"""

from __future__ import annotations

from typing import Any

from ubiops.models.deployment_version_update import DeploymentVersionUpdate


class ExperimentUpdate(DeploymentVersionUpdate):
    openapi_types: dict[str, str] = {
        "name": "str",
        "environment": "str",  # deprecated
        "environment_name": "str",
        "environment_tag": "str",
        "instance_type": "str",
        "instance_type_group_id": "str",
        "instance_type_group_name": "str",
        "description": "str",
        "labels": "dict(str, str)",
        "default_bucket": "str",
    }

    attribute_map: dict[str, str] = {
        "name": "name",
        "environment": "environment",  # deprecated
        "environment_name": "environment_name",
        "environment_tag": "environment_tag",
        "instance_type": "instance_type",
        "instance_type_group_id": "instance_type_group_id",
        "instance_type_group_name": "instance_type_group_name",
        "description": "description",
        "labels": "labels",
        "default_bucket": "default_bucket",
    }

    def __init__(
        self,
        name: str | None = None,
        environment: str | None = None,
        environment_name: str | None = None,
        environment_tag: str | None = None,
        instance_type: str | None = None,
        instance_type_group_id: str | None = None,
        instance_type_group_name: str | None = None,
        description: str | None = None,
        labels: dict[str, str] | None = None,
        default_bucket: str | None = None,
        **kwargs: Any,
    ) -> None:
        """
        ExperimentUpdate
        """

        kwargs.pop("version", None)  # To make sure we don't pass the version twice

        super().__init__(
            id=id,
            version=name,  # Convert name to version
            description=description,
            environment=environment,
            environment_name=environment_name,
            environment_tag=environment_tag,
            instance_type=instance_type,
            instance_type_group_id=instance_type_group_id,
            instance_type_group_name=instance_type_group_name,
            labels=labels,
            default_bucket=default_bucket,
            **kwargs,
        )

        self._name: Any = None
        self._default_bucket: Any = None

        if name is not None:
            self.name = name
        if default_bucket is not None:
            self.default_bucket = default_bucket

    @property
    def name(self) -> str:
        """
        Gets the name of this ExperimentUpdate

        :return: The name of this ExperimentUpdate
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name: str | None) -> None:
        """
        Sets the name of this ExperimentUpdate

        :param name: The name of this ExperimentUpdate
        :type: str
        """
        if self.client_side_validation and name is None:
            raise ValueError("Invalid value for `name`, must not be `None`")
        if self.client_side_validation and (name is not None and not isinstance(name, str)):
            raise ValueError("Parameter `name` must be a string")

        if self.client_side_validation and (name is not None and len(name) < 1):
            raise ValueError("Invalid value for `name`, length must be greater than or equal to `1`")

        self._name = name

    @property
    def default_bucket(self) -> str | None:
        """
        Gets the default_bucket of this ExperimentUpdate

        :return: The default_bucket of this ExperimentUpdate
        :rtype: str
        """
        return self._default_bucket

    @default_bucket.setter
    def default_bucket(self, default_bucket: str | None) -> None:
        """
        Sets the default_bucket of this ExperimentUpdate

        :param default_bucket: The default_bucket of this ExperimentUpdate
        :type: str
        """
        if self.client_side_validation and (default_bucket is not None and not isinstance(default_bucket, str)):
            raise ValueError("Parameter `default_bucket` must be a string")

        if self.client_side_validation and (default_bucket is not None and len(default_bucket) < 1):
            raise ValueError("Invalid value for `default_bucket`, length must be greater than or equal to `1`")

        self._default_bucket = default_bucket
