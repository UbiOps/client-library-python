# coding: utf-8

"""
UbiOps

Client Library to interact with the UbiOps API.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ubiops.training.constants import DEFAULT_TRAINING_DEPLOYMENT_NAME
from ubiops.models.deployment_request_detail import DeploymentRequestDetail

if TYPE_CHECKING:
    import datetime


class ExperimentRunDetail(DeploymentRequestDetail):
    openapi_types: dict[str, str] = {
        "id": "str",
        "experiment": "str",
        "status": "str",
        "time_created": "datetime",
        "time_started": "datetime",
        "time_completed": "datetime",
        "error_message": "str",
        "timeout": "int",
        "input_size": "int",
        "output_size": "int",
        "request_data": "object",
        "result": "object",
    }

    attribute_map: dict[str, str] = {
        "id": "id",
        "experiment": "experiment",
        "status": "status",
        "time_created": "time_created",
        "time_started": "time_started",
        "time_completed": "time_completed",
        "error_message": "error_message",
        "timeout": "timeout",
        "input_size": "input_size",
        "output_size": "output_size",
        "request_data": "request_data",
        "result": "result",
    }

    def __init__(
        self,
        id: str | None = None,
        experiment: str | None = None,
        status: str | None = None,
        time_created: datetime.datetime | str | None = None,
        time_started: datetime.datetime | str | None = None,
        time_completed: datetime.datetime | str | None = None,
        error_message: str | None = None,
        timeout: int | None = None,
        input_size: int | None = None,
        output_size: int | None = None,
        request_data: Any = None,
        result: Any = None,
        **kwargs: Any,
    ) -> None:
        """
        ExperimentRunDetail
        """

        kwargs.pop("version", None)  # To make sure we don't pass the version twice

        super().__init__(
            id=id,
            deployment=kwargs.pop("deployment", DEFAULT_TRAINING_DEPLOYMENT_NAME),
            version=experiment,  # Convert experiment to version
            status=status,
            time_created=time_created,
            time_started=time_started,
            time_completed=time_completed,
            error_message=error_message,
            timeout=timeout,
            input_size=input_size,
            output_size=output_size,
            request_data=request_data,
            result=result,
            **kwargs,
        )

        self._experiment: Any = None

        self.experiment = experiment

    @property
    def experiment(self) -> str | None:
        """
        Gets the experiment of this ExperimentRunDetail

        :return: The experiment of this ExperimentRunDetail
        :rtype: str
        """
        return self._experiment

    @experiment.setter
    def experiment(self, experiment: str | None) -> None:
        """
        Sets the experiment of this ExperimentRunDetail

        :param experiment: The experiment of this ExperimentRunDetail
        :type: str
        """
        if self.client_side_validation and (experiment is not None and not isinstance(experiment, str)):
            raise ValueError("Parameter `experiment` must be a string")

        self._experiment = experiment
