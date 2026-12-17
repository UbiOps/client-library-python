# coding: utf-8

"""
UbiOps

Client Library to interact with the UbiOps API.
"""

from __future__ import annotations

from typing import Any

from ubiops.models.deployment_version_create import DeploymentVersionCreate


class ExperimentCreate(DeploymentVersionCreate):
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
        "request_retention_time": "int",
        "request_retention_mode": "str",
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
        "request_retention_time": "request_retention_time",
        "request_retention_mode": "request_retention_mode",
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
        request_retention_time: int | None = None,
        request_retention_mode: str | None = "full",
        default_bucket: str | None = None,
        **kwargs: Any,
    ) -> None:
        """
        ExperimentCreate
        """

        kwargs.pop("version", None)  # To make sure we don't pass the version twice

        super().__init__(
            version=name,  # Convert name to version
            environment=environment,
            environment_name=environment_name,
            environment_tag=environment_tag,
            instance_type=instance_type,
            instance_type_group_id=instance_type_group_id,
            instance_type_group_name=instance_type_group_name,
            description=description,
            labels=labels,
            request_retention_time=request_retention_time,
            request_retention_mode=request_retention_mode,
            **kwargs,
        )

        self._name: Any = None
        self._default_bucket: Any = None

        self.name = name
        if default_bucket is not None:
            self.default_bucket = default_bucket

    @property
    def name(self) -> str:
        """
        Gets the name of this ExperimentCreate

        :return: The name of this ExperimentCreate
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name: str | None) -> None:
        """
        Sets the name of this ExperimentCreate

        :param name: The name of this ExperimentCreate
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
        Gets the default_bucket of this ExperimentCreate

        :return: The default_bucket of this ExperimentCreate
        :rtype: str
        """
        return self._default_bucket

    @default_bucket.setter
    def default_bucket(self, default_bucket: str | None) -> None:
        """
        Sets the default_bucket of this ExperimentCreate

        :param default_bucket: The default_bucket of this ExperimentCreate
        :type: str
        """
        if self.client_side_validation and (default_bucket is not None and not isinstance(default_bucket, str)):
            raise ValueError("Parameter `default_bucket` must be a string")

        if self.client_side_validation and (default_bucket is not None and len(default_bucket) < 1):
            raise ValueError("Invalid value for `default_bucket`, length must be greater than or equal to `1`")

        self._default_bucket = default_bucket
