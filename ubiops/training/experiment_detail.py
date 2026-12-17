# coding: utf-8

"""
UbiOps

Client Library to interact with the UbiOps API.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ubiops.models.deployment_version_detail import DeploymentVersionDetail

if TYPE_CHECKING:
    import datetime
    from ubiops.models.deployment_version_port import DeploymentVersionPort


class ExperimentDetail(DeploymentVersionDetail):
    openapi_types: dict[str, str] = {
        "id": "str",
        "name": "str",
        "description": "str",
        "environment_name": "str",
        "environment_tag": "str",
        "status": "str",
        "active_revision": "str",
        "latest_revision": "str",
        "instance_type": "str",
        "instance_type_group_id": "str",
        "instance_type_group_name": "str",
        "maximum_instances": "int",
        "minimum_instances": "int",
        "maximum_idle_time": "int",
        "labels": "dict(str, str)",
        "creation_date": "datetime",
        "last_updated": "datetime",
        "request_retention_time": "int",
        "request_retention_mode": "str",
        "maximum_queue_size": "int",
        "restart_request_interruption": "bool",
        "ports": "list[DeploymentVersionPort]",
        "last_file_upload": "datetime",
        "has_request_method": "bool",
        "has_requests_method": "bool",
        "default_bucket": "str",
    }

    attribute_map: dict[str, str] = {
        "id": "id",
        "name": "name",
        "description": "description",
        "environment_name": "environment_name",
        "environment_tag": "environment_tag",
        "status": "status",
        "active_revision": "active_revision",
        "latest_revision": "latest_revision",
        "instance_type": "instance_type",
        "instance_type_group_id": "instance_type_group_id",
        "instance_type_group_name": "instance_type_group_name",
        "maximum_instances": "maximum_instances",
        "minimum_instances": "minimum_instances",
        "maximum_idle_time": "maximum_idle_time",
        "labels": "labels",
        "creation_date": "creation_date",
        "last_updated": "last_updated",
        "request_retention_time": "request_retention_time",
        "request_retention_mode": "request_retention_mode",
        "maximum_queue_size": "maximum_queue_size",
        "restart_request_interruption": "restart_request_interruption",
        "ports": "ports",
        "last_file_upload": "last_file_upload",
        "has_request_method": "has_request_method",
        "has_requests_method": "has_requests_method",
        "default_bucket": "default_bucket",
    }

    def __init__(
        self,
        id: str | None = None,
        name: str | None = None,
        description: str | None = None,
        environment_name: str | None = None,
        environment_tag: str | None = None,
        status: str | None = None,
        active_revision: str | None = None,
        latest_revision: str | None = None,
        instance_type: str | None = None,
        instance_type_group_id: str | None = None,
        instance_type_group_name: str | None = None,
        maximum_instances: int | None = None,
        minimum_instances: int | None = None,
        maximum_idle_time: int | None = None,
        labels: dict[str, str] | None = None,
        creation_date: datetime.datetime | str | None = None,
        last_updated: datetime.datetime | str | None = None,
        request_retention_time: int | None = None,
        request_retention_mode: str | None = None,
        maximum_queue_size: int | None = None,
        restart_request_interruption: bool | None = None,
        ports: list[DeploymentVersionPort | dict] | None = None,
        last_file_upload: datetime.datetime | str | None = None,
        has_request_method: bool | None = None,
        has_requests_method: bool | None = None,
        default_bucket: str | None = None,
        **kwargs: Any,
    ) -> None:
        """
        ExperimentDetail
        """

        kwargs.pop("version", None)  # To make sure we don't pass the version twice

        super().__init__(
            id=id,
            version=name,  # Convert name to version
            description=description,
            environment_name=environment_name,
            environment_tag=environment_tag,
            status=status,
            active_revision=active_revision,
            latest_revision=latest_revision,
            instance_type=instance_type,
            instance_type_group_id=instance_type_group_id,
            instance_type_group_name=instance_type_group_name,
            maximum_instances=maximum_instances,
            minimum_instances=minimum_instances,
            maximum_idle_time=maximum_idle_time,
            labels=labels,
            creation_date=creation_date,
            last_updated=last_updated,
            request_retention_time=request_retention_time,
            request_retention_mode=request_retention_mode,
            maximum_queue_size=maximum_queue_size,
            ports=ports,
            last_file_upload=last_file_upload,
            has_request_method=has_request_method,
            has_requests_method=has_requests_method,
            restart_request_interruption=restart_request_interruption,
            default_bucket=default_bucket,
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
        Gets the name of this ExperimentDetail

        :return: The name of this ExperimentDetail
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name: str | None) -> None:
        """
        Sets the name of this ExperimentDetail

        :param name: The name of this ExperimentDetail
        :type: str
        """
        if self.client_side_validation and name is None:
            raise ValueError("Invalid value for `name`, must not be `None`")
        if self.client_side_validation and (name is not None and not isinstance(name, str)):
            raise ValueError("Parameter `name` must be a string")

        if self.client_side_validation and (name is not None and len(name) > 64):
            raise ValueError("Invalid value for `name`, length must be less than or equal to `64`")
        if self.client_side_validation and (name is not None and len(name) < 1):
            raise ValueError("Invalid value for `name`, length must be greater than or equal to `1`")

        self._name = name

    @property
    def default_bucket(self) -> str:
        """
        Gets the default_bucket of this ExperimentDetail

        :return: The default_bucket of this ExperimentDetail
        :rtype: str
        """
        return self._default_bucket

    @default_bucket.setter
    def default_bucket(self, default_bucket: str | None) -> None:
        """
        Sets the default_bucket of this ExperimentDetail

        :param default_bucket: The default_bucket of this ExperimentDetail
        :type: str
        """
        if self.client_side_validation and default_bucket is None:
            raise ValueError("Invalid value for `default_bucket`, must not be `None`")
        if self.client_side_validation and (default_bucket is not None and not isinstance(default_bucket, str)):
            raise ValueError("Parameter `default_bucket` must be a string")

        if self.client_side_validation and (default_bucket is not None and len(default_bucket) < 1):
            raise ValueError("Invalid value for `default_bucket`, length must be greater than or equal to `1`")

        self._default_bucket = default_bucket
