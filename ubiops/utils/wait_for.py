from __future__ import annotations

import datetime
import time

from typing import Any

from ubiops import CoreApi
from ubiops.api_client import ApiClient
from ubiops.exceptions import ApiException
from ubiops.utils.exceptions import StatusError
from ubiops.training.constants import DEFAULT_TRAINING_DEPLOYMENT_NAME


LOGS_COMPLETION_SECONDS = 20
NO_LOGS_MESSAGE_SECONDS = 20
PENDING_REQUEST_STATUS = "pending"
SUCCESS_STATUSES = ["available", "completed", "confirmation", "success"]
FAILED_STATUSES = ["failed", "cancelled"]


def _wait_for(
    client: ApiClient,
    retrieve_method: str,
    retrieve_kwargs: dict[str, Any],
    object_name: str = "Deployment version",
    timeout: float = 1800,
    quiet: bool = False,
) -> None:
    """
    Wait for base method. Prints status updates with dots if quiet=False.

    :param str retrieve_method: retrieve method to get status updates
    :param dict retrieve_kwargs: the data to pass to the retrieve method
    :param str object_name: reference name for the object to wait for, used to print messages
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    """

    first_iteration = True
    start_time = time.time()
    printed_len = 0

    while True:
        obj = getattr(CoreApi(client), retrieve_method)(**retrieve_kwargs)

        # Print status
        if not quiet:
            # Do at beginning to prevent not showing any output when the request is slow
            if not first_iteration:
                print("\r" + " " * printed_len, end="\r", flush=True)

            print_str = f"{object_name}: {obj.status}"
            printed_len = len(print_str) + 4
            print(print_str, end="", flush=True)

        # Done
        if obj.status in SUCCESS_STATUSES:
            if not quiet:
                print(flush=True)  # Close last \r
            return
        if obj.status in FAILED_STATUSES:
            if not quiet:
                print(flush=True)  # Close last \r

            if hasattr(obj, "error_message"):
                raise StatusError(f"{object_name}: {obj.status}: {obj.error_message}")
            raise StatusError(f"{object_name}: {obj.status}")

        # Handle timeout
        if time.time() - start_time > timeout:
            raise ApiException(status=504, reason=f"{object_name} Timeout", body="Timeout was reached")

        # Wait and print dots
        for _ in range(3):
            time.sleep(1)
            if not quiet:
                print(".", end="", flush=True)

        time.sleep(1)
        first_iteration = False


def _wait_for_logs(
    client: ApiClient,
    project_name: str,
    query: str,
    retrieve_method: str,
    retrieve_kwargs: dict[str, Any],
    object_name: str = "Deployment version",
    start: str | int | None = None,
    timeout: float = 1800,
) -> None:
    """
    Stream logs with the given filters and start date

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str query: the log query to apply
    :param retrieve_method: retrieve method to get status updates
    :param dict retrieve_kwargs: the data to pass to the retrieve method
    :param str object_name: reference name for the object to wait for, used to print messages
    :param str start: Start date for streaming logs in iso format nanoseconds. If None, now(UTC) will be used.
    :param float|None timeout: the maximum time to wait
    """

    if start is None:
        start = datetime.datetime.now(tz=datetime.UTC).isoformat(timespec="microseconds")

    retrieve_time = time.time()
    waiting_start_time = time.time()
    status_completion_time = None

    while True:
        obj = getattr(CoreApi(client), retrieve_method)(**retrieve_kwargs)

        # When done, wait a bit longer for logs that arrive later
        if status_completion_time:
            if time.time() - status_completion_time > LOGS_COMPLETION_SECONDS:
                if obj.status in SUCCESS_STATUSES:
                    print(f"{object_name}: {obj.status}", flush=True)
                    return
                if obj.status in FAILED_STATUSES:
                    if hasattr(obj, "error_message"):
                        raise StatusError(f"{object_name}: {obj.status}: {obj.error_message}")
                    raise StatusError(f"{object_name}: {obj.status}")

        elif obj.status in SUCCESS_STATUSES + FAILED_STATUSES:
            status_completion_time = time.time()

        while True:
            logs = CoreApi(api_client=client).logs_list(
                project_name=project_name,
                query=query,
                start=start,
                end=time.time_ns(),
                limit=1000,
            )

            has_logs = False
            for log in logs:
                if not log.log:
                    continue

                has_logs = True
                print(log.log.strip("\n"), flush=True)  # Remove additional blank lines

            if has_logs:
                # Add 1 nanosecond to move to the next log
                start = logs[-1].timestamp + 1
                retrieve_time = time.time()

            if time.time() - retrieve_time > NO_LOGS_MESSAGE_SECONDS:
                print(
                    "No logs have been received for the last %.0f seconds" % (time.time() - retrieve_time),
                    flush=True,
                )

            # Handle timeout
            if time.time() - waiting_start_time > timeout:
                raise ApiException(
                    status=504,
                    reason=f"{object_name} Timeout",
                    body="Timeout was reached",
                )

            time.sleep(3)

            if not has_logs:
                time.sleep(3)
                break


def _wait_for_deployment_version_status(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    version: str,
    start_date: str | None,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
    object_name: str = "Deployment version",
) -> None:
    """
    Wait for a deployment version to be ready: wait for the status of the deployment version to be available. Use this
    as fallback for when you don't have the permission to retrieve the status of the environment.

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str version: the version of the deployment
    :param str start_date: start date for retrieving logs in iso-format
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the environment tag and deployment revision were first seen as completed to make
        sure all logs are retrieved. Logs will be shown starting from environment tag and deployment revision creation
        times.
    :param str object_name: reference name for the version object, used to print success message
    """

    retrieve_method = "deployment_versions_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "deployment_name": deployment_name,
        "version": version,
    }
    try:
        if stream_logs and not quiet:
            _wait_for_logs(
                client=client,
                project_name=project_name,
                query=f"| deployment_name=`{deployment_name}` and deployment_version=`{version}`",
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name=object_name,
                start=start_date,
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name=object_name,
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def _wait_for_deployment_version(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    version: str,
    revision_id: str | None = None,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
    object_name: str = "Deployment version",
) -> None:
    """
    Wait for a deployment version to be ready: wait for the environment tag and deployment revision to complete. This
    function is used for both deployment versions and experiments.

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str version: the version of the deployment
    :param str revision_id: the build id of the revision - if not provided, the latest revision will be used
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the environment tag and deployment revision were first seen as completed to make
        sure all logs are retrieved. Logs will be shown starting from environment tag and deployment revision creation
        times.
    :param str object_name: reference name for the version object, used to print success message
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    start_time = time.time()
    version_data = CoreApi(client).deployment_versions_get(
        project_name=project_name, deployment_name=deployment_name, version=version
    )

    if not revision_id:
        revision_id = version_data.latest_revision

    if version_data.environment_name:
        try:
            wait_for_environment(
                client=client,
                project_name=project_name,
                environment_name=version_data.environment_name,
                tag_name=version_data.environment_tag,
                timeout=timeout,
                quiet=quiet,
                stream_logs=stream_logs,
            )
        except ApiException as e:
            if e.status == 403:
                # In case you don't have permission to retrieve the environment status, use the deployment version
                # status
                _wait_for_deployment_version_status(
                    client=client,
                    project_name=project_name,
                    deployment_name=deployment_name,
                    version=version,
                    start_date=(
                        version_data.last_updated.isoformat(timespec="milliseconds")
                        if version_data.last_updated
                        else None
                    ),
                    timeout=timeout,
                    quiet=quiet,
                    stream_logs=stream_logs,
                    object_name="Deployment version",
                )
            else:
                raise

    elapsed_time = time.time() - start_time

    if revision_id:
        wait_for_revision(
            client=client,
            project_name=project_name,
            deployment_name=deployment_name,
            version=version,
            revision_id=revision_id,
            timeout=timeout - elapsed_time,
            quiet=quiet,
            stream_logs=stream_logs,
        )

    if not quiet:
        version_data = CoreApi(client).deployment_versions_get(
            project_name=project_name, deployment_name=deployment_name, version=version
        )
        print(f"{object_name}: {version_data.status}", flush=True)


def _wait_for_logs_deployment_request(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    request_id: str,
    retrieve_method: str,
    retrieve_kwargs: dict[str, Any],
    timeout: float = 1800,
    object_name: str = "Deployment request",
) -> None:
    """
    Wait for a deployment request to be completed and stream logs while waiting. This function is used for deployment
    (version) requests, experiment runs and deployment requests that are part of a pipeline request.

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str request_id: the id of the request
    :param retrieve_method: retrieve method to get status updates
    :param dict retrieve_kwargs: the data to pass to the retrieve method
    :param float timeout: the maximum time to wait
    :param str object_name: reference name for the request object, used to print success message
    """

    request_details = getattr(CoreApi(client), retrieve_method)(**retrieve_kwargs)
    _wait_for_logs(
        client=client,
        project_name=project_name,
        query=f"| deployment_name=`{deployment_name}` and deployment_version=`{request_details.version}`"
        f" and deployment_request_id!~`.+` or deployment_request_id=`{request_id}`",
        retrieve_method=retrieve_method,
        retrieve_kwargs=retrieve_kwargs,
        object_name=object_name,
        start=request_details.time_created.isoformat(timespec="milliseconds"),
        timeout=timeout,
    )


def _wait_for_logs_pipeline_request(
    client: ApiClient,
    project_name: str,
    retrieve_method: str,
    retrieve_kwargs: dict[str, Any],
    object_name: str = "Pipeline request",
    timeout: float = 1800,
) -> None:
    """
    Wait for a pipeline request to be completed and stream logs while waiting

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param retrieve_method: retrieve method to get status updates
    :param dict retrieve_kwargs: the data to pass to the retrieve method
    :param str object_name: reference name for the request object, used to print success message
    :param float timeout: the maximum time to wait
    """

    sequence_id = None

    while True:
        request_details = getattr(CoreApi(client), retrieve_method)(**retrieve_kwargs)

        # Combine deployment and sub-pipeline requests to one list
        object_requests = [(request, "deployment") for request in request_details.deployment_requests]
        object_requests.extend([(request, "pipeline") for request in request_details.pipeline_requests])

        # Sort on sequence_id
        object_requests = sorted(object_requests, key=lambda k: k[0].sequence_id)

        # Wait for all objects in the pipeline to finish
        waiting_for_requests = False
        for request, object_type in object_requests:
            # Wait only for the objects we didn't wait for yet
            if sequence_id and request.sequence_id <= sequence_id:
                continue

            waiting_for_requests = True
            sequence_id = request.sequence_id
            object_request_name = f"Request to '{request.pipeline_object}'"
            object_retrieve_kwargs = {
                "project_name": project_name,
                "version": request.version,
                "request_id": request.id,
                "metadata_only": True,
            }

            print(f"Start retrieving logs for '{request.pipeline_object}'")

            # Deployments
            if object_type == "deployment":
                _wait_for_logs_deployment_request(
                    client=client,
                    project_name=project_name,
                    deployment_name=request.deployment,
                    request_id=request.id,
                    retrieve_method="deployment_version_requests_get",
                    retrieve_kwargs={
                        **object_retrieve_kwargs,
                        "deployment_name": request.deployment,
                    },
                    object_name=object_request_name,
                    timeout=timeout,
                )

            # Sub-pipelines
            elif object_type == "pipeline":
                _wait_for_logs_pipeline_request(
                    client=client,
                    project_name=project_name,
                    retrieve_method="pipeline_version_requests_get",
                    retrieve_kwargs={
                        **object_retrieve_kwargs,
                        "pipeline_name": request.pipeline,
                    },
                    object_name=object_request_name,
                    timeout=timeout,
                )

        if request_details.status in SUCCESS_STATUSES:
            print(f"{object_name}: {request_details.status}", flush=True)
            return
        if request_details.status in FAILED_STATUSES:
            if hasattr(request_details, "error_message"):
                raise StatusError(f"{object_name}: {request_details.status}: {request_details.error_message}")
            raise StatusError(f"{object_name}: {request_details.status}")

        # We are not waiting for any deployment request in this iteration, just waiting for the pipeline request status
        if not waiting_for_requests:
            time.sleep(2)


def wait_for_deployment_version(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    version: str,
    revision_id: str | None = None,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for a deployment version to be ready: wait for the environment tag and deployment revision to complete

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str version: the version of the deployment
    :param str revision_id: the build id of the revision - if not provided, the latest revision will be used
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the environment tag and deployment revision were first seen as completed to make
        sure all logs are retrieved. Logs will be shown starting from environment tag and deployment revision creation
        times.
    """

    try:
        _wait_for_deployment_version(
            client=client,
            project_name=project_name,
            deployment_name=deployment_name,
            version=version,
            revision_id=revision_id,
            timeout=timeout,
            quiet=quiet,
            stream_logs=stream_logs,
            object_name="Deployment version",
        )
    except KeyboardInterrupt:
        pass


def wait_for_experiment(
    client: ApiClient,
    project_name: str,
    experiment_name: str,
    revision_id: str | None = None,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for an experiment to be ready

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str experiment_name: the name of the experiment
    :param str revision_id: the id of the revision - if not provided, the latest revision will be used
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the environment tag and deployment revision were first seen as completed to make
        sure all logs are retrieved. Logs will be shown starting from environment tag and deployment revision creation
        times.
    """

    try:
        _wait_for_deployment_version(
            client=client,
            project_name=project_name,
            deployment_name=DEFAULT_TRAINING_DEPLOYMENT_NAME,
            version=experiment_name,
            revision_id=revision_id,
            timeout=timeout,
            quiet=quiet,
            stream_logs=stream_logs,
            object_name="Experiment",
        )
    except KeyboardInterrupt:
        pass


def wait_for_environment(
    client: ApiClient,
    project_name: str,
    environment_name: str,
    tag_name: str | None = None,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for an environment tag to be ready

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str environment_name: the name of the environment
    :param str tag_name: the environment tag
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the environment tag was first seen as completed to make sure all logs are retrieved.
        Logs will be shown from environment tag creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    # Get the environment details
    api = CoreApi(client)
    environment = api.environments_get(project_name=project_name, environment_name=environment_name)
    if tag_name:
        tag = api.environment_tags_get(project_name=project_name, environment_name=environment_name, tag_name=tag_name)
    else:
        tags = api.environment_tags_list(project_name=project_name, environment_name=environment_name)
        if len(tags) == 0:
            raise ApiException(
                status=404,
                reason="Not Found",
                body=f"No tag found for environment {environment_name}",
            )
        tag = tags[0]

    if environment.system:
        if not quiet:
            print("Environment: success", flush=True)
        return

    retrieve_method = "environment_tags_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "environment_name": environment_name,
        "tag_name": tag.name,
    }

    try:
        if stream_logs and not quiet:
            _wait_for_logs(
                client=client,
                project_name=project_name,
                query=f"| environment_name=`{environment_name}` and environment_tag=`{tag.name}`",
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Environment",
                start=(
                    environment.last_updated.isoformat(timespec="milliseconds") if environment.last_updated else None
                ),
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Environment",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_revision(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    version: str,
    revision_id: str,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for a deployment revision to be ready

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str version: the version of the deployment
    :param str revision_id: the build id of the revision
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the deployment revision was first seen as completed to make sure all logs are
        retrieved. Logs will be shown from revision creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    retrieve_method = "revisions_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "deployment_name": deployment_name,
        "version": version,
        "revision_id": revision_id,
    }

    try:
        if stream_logs and not quiet:
            request_details = getattr(CoreApi(client), retrieve_method)(**retrieve_kwargs)
            _wait_for_logs(
                client=client,
                project_name=project_name,
                query=f"| deployment_name=`{deployment_name}` and deployment_version=`{version}`"
                f" and deployment_version_revision_id=`{revision_id}`",
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Deployment revision",
                start=request_details.creation_date.isoformat(timespec="milliseconds"),
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Deployment revision",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_deployment_request(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    request_id: str,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for a deployment request to be completed

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str request_id: the id of the request
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the request was first seen as completed to make sure all logs are retrieved. Logs
        will be shown from request creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    retrieve_method = "deployment_requests_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "deployment_name": deployment_name,
        "request_id": request_id,
        "metadata_only": True,
    }

    try:
        if stream_logs and not quiet:
            _wait_for_logs_deployment_request(
                client=client,
                project_name=project_name,
                deployment_name=deployment_name,
                request_id=request_id,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Deployment request",
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Deployment request",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_deployment_version_request(
    client: ApiClient,
    project_name: str,
    deployment_name: str,
    version: str,
    request_id: str,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for a deployment version request to be completed

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str deployment_name: the name of the deployment
    :param str version: the version of the deployment
    :param str request_id: the id of the request
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the request was first seen as completed to make sure all logs are retrieved. Logs
        will be shown from request creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    retrieve_method = "deployment_version_requests_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "deployment_name": deployment_name,
        "version": version,
        "request_id": request_id,
        "metadata_only": True,
    }

    try:
        if stream_logs and not quiet:
            _wait_for_logs_deployment_request(
                client=client,
                project_name=project_name,
                deployment_name=deployment_name,
                request_id=request_id,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Deployment version request",
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Deployment version request",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_experiment_run(
    client: ApiClient,
    project_name: str,
    experiment_name: str,
    run_id: str,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for an experiment run to be completed

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str experiment_name: the name of the experiment
    :param str run_id: the id of the training run
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the training run was first seen as completed to make sure all logs are retrieved.
        Logs will be shown from training run creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    retrieve_method = "deployment_version_requests_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "deployment_name": DEFAULT_TRAINING_DEPLOYMENT_NAME,
        "version": experiment_name,
        "request_id": run_id,
        "metadata_only": True,
    }

    try:
        if stream_logs and not quiet:
            _wait_for_logs_deployment_request(
                client=client,
                project_name=project_name,
                deployment_name=DEFAULT_TRAINING_DEPLOYMENT_NAME,
                request_id=run_id,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Experiment run",
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Experiment run",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_pipeline_request(
    client: ApiClient,
    project_name: str,
    pipeline_name: str,
    request_id: str,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for a pipeline request to be completed

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str pipeline_name: the name of the pipeline
    :param str request_id: the id of the request
    :param float timeout: The maximum time to wait. When stream_logs=True, this it the maximum time to wait for each
        deployment request
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the request was first seen as completed to make sure all logs are retrieved. Logs
        will be shown from request creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    retrieve_method = "pipeline_requests_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "pipeline_name": pipeline_name,
        "request_id": request_id,
        "metadata_only": True,
    }

    try:
        if stream_logs and not quiet:
            _wait_for_logs_pipeline_request(
                client=client,
                project_name=project_name,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Pipeline request",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_pipeline_version_request(
    client: ApiClient,
    project_name: str,
    pipeline_name: str,
    version: str,
    request_id: str,
    timeout: float = 1800,
    quiet: bool = False,
    stream_logs: bool = False,
) -> None:
    """
    Wait for a pipeline version request to be completed

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str pipeline_name: the name of the pipeline
    :param str version: the version of the pipeline
    :param str request_id: the id of the request
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    :param bool stream_logs: Whether to stream logs while waiting, only used when quiet=False. When set to True, we will
        wait 20 seconds longer than the request was first seen as completed to make sure all logs are retrieved. Logs
        will be shown from request creation time onwards.
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    retrieve_method = "pipeline_version_requests_get"
    retrieve_kwargs = {
        "project_name": project_name,
        "pipeline_name": pipeline_name,
        "version": version,
        "request_id": request_id,
        "metadata_only": True,
    }

    try:
        if stream_logs and not quiet:
            _wait_for_logs_pipeline_request(
                client=client,
                project_name=project_name,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                timeout=timeout,
            )
        else:
            _wait_for(
                client=client,
                retrieve_method=retrieve_method,
                retrieve_kwargs=retrieve_kwargs,
                object_name="Pipeline version request",
                timeout=timeout,
                quiet=quiet,
            )
    except KeyboardInterrupt:
        pass


def wait_for_export(
    client: ApiClient,
    project_name: str,
    export_id: str,
    timeout: float = 1800,
    quiet: bool = False,
) -> None:
    """
    Wait for an export to be completed

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str export_id: the id of the export
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    try:
        _wait_for(
            client=client,
            retrieve_method="exports_get",
            retrieve_kwargs={"project_name": project_name, "export_id": export_id},
            object_name="Export",
            timeout=timeout,
            quiet=quiet,
        )
    except KeyboardInterrupt:
        pass


def wait_for_import(
    client: ApiClient,
    project_name: str,
    import_id: str,
    timeout: float = 1800,
    quiet: bool = False,
) -> None:
    """
    Wait for an import to be completed or ready for confirmation

    :param ubiops.ApiClient client: a preconfigured UbiOps client
    :param str project_name: the name of the project
    :param str import_id: the id of the import
    :param float timeout: the maximum time to wait
    :param bool quiet: whether to suppress informational messages
    """

    if not isinstance(client, ApiClient):
        raise AssertionError("Provided client is not of type ubiops.ApiClient")

    try:
        _wait_for(
            client=client,
            retrieve_method="imports_get",
            retrieve_kwargs={"project_name": project_name, "import_id": import_id},
            object_name="Import",
            timeout=timeout,
            quiet=quiet,
        )
    except KeyboardInterrupt:
        pass
