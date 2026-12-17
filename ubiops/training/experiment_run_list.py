# coding: utf-8

"""
UbiOps

Client Library to interact with the UbiOps API.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ubiops.training.constants import DEFAULT_TRAINING_DEPLOYMENT_NAME
from ubiops.models.deployment_request_list import DeploymentRequestList

if TYPE_CHECKING:
    import datetime


class ExperimentRunList(DeploymentRequestList):
    openapi_types: dict[str, str] = {
        "id": "str",
        "experiment": "str",
        "status": "str",
        "success": "bool",
        "time_created": "datetime",
        "time_started": "datetime",
        "time_completed": "datetime",
    }

    attribute_map: dict[str, str] = {
        "id": "id",
        "experiment": "experiment",
        "status": "status",
        "success": "success",
        "time_created": "time_created",
        "time_started": "time_started",
        "time_completed": "time_completed",
    }

    def __init__(
        self,
        id: str | None = None,
        experiment: str | None = None,
        status: str | None = None,
        success: bool | None = None,
        time_created: datetime.datetime | str | None = None,
        time_started: datetime.datetime | str | None = None,
        time_completed: datetime.datetime | str | None = None,
        **kwargs: Any,
    ) -> None:
        """
        ExperimentRunList
        """

        kwargs.pop("version", None)  # To make sure we don't pass the version twice

        super().__init__(
            id=id,
            deployment=kwargs.pop("deployment", DEFAULT_TRAINING_DEPLOYMENT_NAME),
            version=experiment,  # Convert experiment to version
            status=status,
            success=success,
            time_created=time_created,
            time_started=time_started,
            time_completed=time_completed,
            **kwargs,
        )

        self._experiment: Any = None

        self.experiment = experiment

    @property
    def experiment(self) -> str | None:
        """
        Gets the experiment of this ExperimentRunList

        :return: The experiment of this ExperimentRunList
        :rtype: str
        """
        return self._experiment

    @experiment.setter
    def experiment(self, experiment: str | None) -> None:
        """
        Sets the experiment of this ExperimentRunList

        :param experiment: The experiment of this ExperimentRunList
        :type: str
        """
        if self.client_side_validation and (experiment is not None and not isinstance(experiment, str)):
            raise ValueError("Parameter `experiment` must be a string")

        self._experiment = experiment
