# ubiops.CoreApi

All URIs are relative to *https://api.ubiops.com/v2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**batch_deployment_requests_create**](./DeploymentRequests.md#batch_deployment_requests_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/requests/batch | Create a batch deployment request
[**batch_deployment_version_requests_create**](./DeploymentRequests.md#batch_deployment_version_requests_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/batch | Create a batch deployment version request
[**deployment_requests_batch_cancel**](./DeploymentRequests.md#deployment_requests_batch_cancel) | **POST** /projects/{project_name}/deployments/{deployment_name}/requests/cancel | Cancel multiple deployment requests
[**deployment_requests_batch_delete**](./DeploymentRequests.md#deployment_requests_batch_delete) | **POST** /projects/{project_name}/deployments/{deployment_name}/requests/delete | Delete multiple deployment requests
[**deployment_requests_batch_get**](./DeploymentRequests.md#deployment_requests_batch_get) | **POST** /projects/{project_name}/deployments/{deployment_name}/requests/collect | Retrieve multiple deployment requests
[**deployment_requests_create**](./DeploymentRequests.md#deployment_requests_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/requests | Create a direct deployment request
[**deployment_requests_delete**](./DeploymentRequests.md#deployment_requests_delete) | **DELETE** /projects/{project_name}/deployments/{deployment_name}/requests/{request_id} | Delete a deployment request
[**deployment_requests_get**](./DeploymentRequests.md#deployment_requests_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/requests/{request_id} | Get a deployment request
[**deployment_requests_input_get**](./DeploymentRequests.md#deployment_requests_input_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/requests/{request_id}/input | Get a deployment request input
[**deployment_requests_list**](./DeploymentRequests.md#deployment_requests_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/requests | List deployment requests
[**deployment_requests_output_get**](./DeploymentRequests.md#deployment_requests_output_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/requests/{request_id}/output | Get a deployment request output
[**deployment_requests_update**](./DeploymentRequests.md#deployment_requests_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name}/requests/{request_id} | Update a deployment request
[**deployment_version_requests_batch_cancel**](./DeploymentRequests.md#deployment_version_requests_batch_cancel) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/cancel | Delete multiple deployment version requests
[**deployment_version_requests_batch_delete**](./DeploymentRequests.md#deployment_version_requests_batch_delete) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/delete | Delete multiple deployment version requests
[**deployment_version_requests_batch_get**](./DeploymentRequests.md#deployment_version_requests_batch_get) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/collect | Retrieve multiple deployment version requests
[**deployment_version_requests_create**](./DeploymentRequests.md#deployment_version_requests_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests | Create a direct deployment version request
[**deployment_version_requests_delete**](./DeploymentRequests.md#deployment_version_requests_delete) | **DELETE** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/{request_id} | Delete a deployment version request
[**deployment_version_requests_get**](./DeploymentRequests.md#deployment_version_requests_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/{request_id} | Get a deployment version request
[**deployment_version_requests_input_get**](./DeploymentRequests.md#deployment_version_requests_input_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/{request_id}/input | Get a deployment request input
[**deployment_version_requests_list**](./DeploymentRequests.md#deployment_version_requests_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests | List deployment version requests
[**deployment_version_requests_output_get**](./DeploymentRequests.md#deployment_version_requests_output_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/{request_id}/output | Get a deployment request output
[**deployment_version_requests_update**](./DeploymentRequests.md#deployment_version_requests_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/requests/{request_id} | Update a deployment version request
[**deployment_audit_events_list**](./Deployments.md#deployment_audit_events_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/audit | List audit events for a deployment
[**deployment_environment_variables_copy**](./Deployments.md#deployment_environment_variables_copy) | **POST** /projects/{project_name}/deployments/{deployment_name}/copy-environment-variables | Copy deployment environment variable
[**deployment_environment_variables_create**](./Deployments.md#deployment_environment_variables_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/environment-variables | Create deployment environment variable
[**deployment_environment_variables_delete**](./Deployments.md#deployment_environment_variables_delete) | **DELETE** /projects/{project_name}/deployments/{deployment_name}/environment-variables/{id} | Delete deployment environment variable
[**deployment_environment_variables_get**](./Deployments.md#deployment_environment_variables_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/environment-variables/{id} | Get deployment environment variable
[**deployment_environment_variables_list**](./Deployments.md#deployment_environment_variables_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/environment-variables | List deployment environment variables
[**deployment_environment_variables_update**](./Deployments.md#deployment_environment_variables_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name}/environment-variables/{id} | Update deployment environment variable
[**deployment_version_environment_variables_copy**](./Deployments.md#deployment_version_environment_variables_copy) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/copy-environment-variables | Copy deployment version environment variable
[**deployment_version_environment_variables_create**](./Deployments.md#deployment_version_environment_variables_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/environment-variables | Create deployment version environment variable
[**deployment_version_environment_variables_delete**](./Deployments.md#deployment_version_environment_variables_delete) | **DELETE** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/environment-variables/{id} | Delete deployment version environment variable
[**deployment_version_environment_variables_get**](./Deployments.md#deployment_version_environment_variables_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/environment-variables/{id} | Get deployment version environment variable
[**deployment_version_environment_variables_list**](./Deployments.md#deployment_version_environment_variables_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/environment-variables | List deployment version environment variables
[**deployment_version_environment_variables_update**](./Deployments.md#deployment_version_environment_variables_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/environment-variables/{id} | Update deployment version environment variable
[**deployment_versions_create**](./Deployments.md#deployment_versions_create) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions | Create deployment versions
[**deployment_versions_delete**](./Deployments.md#deployment_versions_delete) | **DELETE** /projects/{project_name}/deployments/{deployment_name}/versions/{version} | Delete deployment version
[**deployment_versions_get**](./Deployments.md#deployment_versions_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version} | Get deployment version
[**deployment_versions_list**](./Deployments.md#deployment_versions_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions | List deployment versions
[**deployment_versions_update**](./Deployments.md#deployment_versions_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name}/versions/{version} | Update deployment version
[**deployments_create**](./Deployments.md#deployments_create) | **POST** /projects/{project_name}/deployments | Create deployments
[**deployments_delete**](./Deployments.md#deployments_delete) | **DELETE** /projects/{project_name}/deployments/{deployment_name} | Delete a deployment
[**deployments_get**](./Deployments.md#deployments_get) | **GET** /projects/{project_name}/deployments/{deployment_name} | Get details of a deployment
[**deployments_list**](./Deployments.md#deployments_list) | **GET** /projects/{project_name}/deployments | List deployments
[**deployments_update**](./Deployments.md#deployments_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name} | Update a deployment
[**revisions_file_download**](./Deployments.md#revisions_file_download) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/revisions/{revision_id}/download | Download deployment file
[**revisions_file_upload**](./Deployments.md#revisions_file_upload) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/revisions | Upload deployment file
[**revisions_get**](./Deployments.md#revisions_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/revisions/{revision_id} | Get revision
[**revisions_list**](./Deployments.md#revisions_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/revisions | List revisions
[**revisions_rebuild**](./Deployments.md#revisions_rebuild) | **POST** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/revisions/{revision_id}/rebuild | Rebuild revision
[**template_deployments_list**](./Deployments.md#template_deployments_list) | **GET** /template-deployments | List template deployments
[**environment_tag_dependencies_list**](./Environments.md#environment_tag_dependencies_list) | **GET** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/dependency-files | List dependency files
[**environment_tag_secrets_copy**](./Environments.md#environment_tag_secrets_copy) | **POST** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/copy-secrets | Copy tag secret
[**environment_tag_secrets_create**](./Environments.md#environment_tag_secrets_create) | **POST** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/secrets | Create tag secret
[**environment_tag_secrets_delete**](./Environments.md#environment_tag_secrets_delete) | **DELETE** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/secrets/{id} | Delete tag secret
[**environment_tag_secrets_get**](./Environments.md#environment_tag_secrets_get) | **GET** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/secrets/{id} | Get tag secret
[**environment_tag_secrets_list**](./Environments.md#environment_tag_secrets_list) | **GET** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/secrets | List tag secrets
[**environment_tag_secrets_update**](./Environments.md#environment_tag_secrets_update) | **PATCH** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/secrets/{id} | Update tag secret
[**environment_tags_build**](./Environments.md#environment_tags_build) | **POST** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/build | Build tag
[**environment_tags_create**](./Environments.md#environment_tags_create) | **POST** /projects/{project_name}/environments/{environment_name}/tags | Create tag
[**environment_tags_delete**](./Environments.md#environment_tags_delete) | **DELETE** /projects/{project_name}/environments/{environment_name}/tags/{tag_name} | Delete tag
[**environment_tags_download**](./Environments.md#environment_tags_download) | **GET** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/download | Download tag file
[**environment_tags_get**](./Environments.md#environment_tags_get) | **GET** /projects/{project_name}/environments/{environment_name}/tags/{tag_name} | Get tag
[**environment_tags_list**](./Environments.md#environment_tags_list) | **GET** /projects/{project_name}/environments/{environment_name}/tags | List tags
[**environment_tags_rebuild**](./Environments.md#environment_tags_rebuild) | **POST** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/rebuild | Rebuild tag
[**environment_tags_update**](./Environments.md#environment_tags_update) | **PATCH** /projects/{project_name}/environments/{environment_name}/tags/{tag_name} | Update tag
[**environment_tags_usage**](./Environments.md#environment_tags_usage) | **GET** /projects/{project_name}/environments/{environment_name}/tags/{tag_name}/usage | List usage of tag
[**environments_create**](./Environments.md#environments_create) | **POST** /projects/{project_name}/environments | Create environments
[**environments_delete**](./Environments.md#environments_delete) | **DELETE** /projects/{project_name}/environments/{environment_name} | Delete environment
[**environments_get**](./Environments.md#environments_get) | **GET** /projects/{project_name}/environments/{environment_name} | Get environment
[**environments_list**](./Environments.md#environments_list) | **GET** /projects/{project_name}/environments | List environments
[**environments_update**](./Environments.md#environments_update) | **PATCH** /projects/{project_name}/environments/{environment_name} | Update environment
[**buckets_create**](./Files.md#buckets_create) | **POST** /projects/{project_name}/buckets | Create bucket
[**buckets_delete**](./Files.md#buckets_delete) | **DELETE** /projects/{project_name}/buckets/{bucket_name} | Delete a bucket
[**buckets_get**](./Files.md#buckets_get) | **GET** /projects/{project_name}/buckets/{bucket_name} | Get details of a bucket
[**buckets_list**](./Files.md#buckets_list) | **GET** /projects/{project_name}/buckets | List buckets
[**buckets_update**](./Files.md#buckets_update) | **PATCH** /projects/{project_name}/buckets/{bucket_name} | Update a bucket
[**files_complete_multipart_upload**](./Files.md#files_complete_multipart_upload) | **POST** /projects/{project_name}/buckets/{bucket_name}/files/{file}/complete-multipart-upload | Complete multipart upload
[**files_delete**](./Files.md#files_delete) | **DELETE** /projects/{project_name}/buckets/{bucket_name}/files/{file} | Delete a file
[**files_download**](./Files.md#files_download) | **GET** /projects/{project_name}/buckets/{bucket_name}/files/{file}/download | Download a file
[**files_get**](./Files.md#files_get) | **GET** /projects/{project_name}/buckets/{bucket_name}/files/{file} | Get a file
[**files_list**](./Files.md#files_list) | **GET** /projects/{project_name}/buckets/{bucket_name}/files | List files
[**files_start_multipart_upload**](./Files.md#files_start_multipart_upload) | **POST** /projects/{project_name}/buckets/{bucket_name}/files/{file}/start-multipart-upload | Start multipart upload
[**files_upload**](./Files.md#files_upload) | **POST** /projects/{project_name}/buckets/{bucket_name}/files/{file} | Upload a file
[**exports_create**](./ImportsAndExports.md#exports_create) | **POST** /projects/{project_name}/exports | Create an export
[**exports_delete**](./ImportsAndExports.md#exports_delete) | **DELETE** /projects/{project_name}/exports/{export_id} | Delete an export
[**exports_download**](./ImportsAndExports.md#exports_download) | **GET** /projects/{project_name}/exports/{export_id}/download | Download an export
[**exports_get**](./ImportsAndExports.md#exports_get) | **GET** /projects/{project_name}/exports/{export_id} | Get an export
[**exports_list**](./ImportsAndExports.md#exports_list) | **GET** /projects/{project_name}/exports | List exports
[**imports_create**](./ImportsAndExports.md#imports_create) | **POST** /projects/{project_name}/imports | Create an import
[**imports_delete**](./ImportsAndExports.md#imports_delete) | **DELETE** /projects/{project_name}/imports/{import_id} | Delete an import
[**imports_download**](./ImportsAndExports.md#imports_download) | **GET** /projects/{project_name}/imports/{import_id}/download | Download an import
[**imports_get**](./ImportsAndExports.md#imports_get) | **GET** /projects/{project_name}/imports/{import_id} | Get an import
[**imports_list**](./ImportsAndExports.md#imports_list) | **GET** /projects/{project_name}/imports | List imports
[**imports_update**](./ImportsAndExports.md#imports_update) | **PATCH** /projects/{project_name}/imports/{import_id} | Confirm an import
[**instance_events_list**](./Instances.md#instance_events_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/instances/{instance_id}/events | List events for instances
[**instance_type_groups_create**](./Instances.md#instance_type_groups_create) | **POST** /projects/{project_name}/instance-type-groups | Create instance type group
[**instance_type_groups_delete**](./Instances.md#instance_type_groups_delete) | **DELETE** /projects/{project_name}/instance-type-groups/{instance_type_group_id} | Delete instance type group
[**instance_type_groups_get**](./Instances.md#instance_type_groups_get) | **GET** /projects/{project_name}/instance-type-groups/{instance_type_group_id} | Get instance type group
[**instance_type_groups_list**](./Instances.md#instance_type_groups_list) | **GET** /projects/{project_name}/instance-type-groups | List instance type groups
[**instance_type_groups_update**](./Instances.md#instance_type_groups_update) | **PATCH** /projects/{project_name}/instance-type-groups/{instance_type_group_id} | Update instance type group
[**instance_type_groups_usage**](./Instances.md#instance_type_groups_usage) | **GET** /projects/{project_name}/instance-type-groups/{instance_type_group_id}/usage | List usage of instance type group
[**instance_types_list**](./Instances.md#instance_types_list) | **GET** /projects/{project_name}/instance-types | List instance types
[**instances_get**](./Instances.md#instances_get) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/instances/{instance_id} | Get instance for deployment versions
[**instances_list**](./Instances.md#instances_list) | **GET** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/instances | List instances for deployment versions
[**instances_update**](./Instances.md#instances_update) | **PATCH** /projects/{project_name}/deployments/{deployment_name}/versions/{version}/instances/{instance_id} | Update instance for deployment versions
[**project_instances_get**](./Instances.md#project_instances_get) | **GET** /projects/{project_name}/instances/{instance_id} | Get instance for projects
[**project_instances_list**](./Instances.md#project_instances_list) | **GET** /projects/{project_name}/instances | List instances for projects
[**project_instances_update**](./Instances.md#project_instances_update) | **PATCH** /projects/{project_name}/instances/{instance_id} | Update instance for projects
[**metrics_create**](./Metrics.md#metrics_create) | **POST** /projects/{project_name}/metrics | Create metrics
[**metrics_delete**](./Metrics.md#metrics_delete) | **DELETE** /projects/{project_name}/metrics/{metric_name} | Delete metric
[**metrics_get**](./Metrics.md#metrics_get) | **GET** /projects/{project_name}/metrics/{metric_name} | Get metric
[**metrics_list**](./Metrics.md#metrics_list) | **GET** /projects/{project_name}/metrics | List metrics
[**metrics_update**](./Metrics.md#metrics_update) | **PATCH** /projects/{project_name}/metrics/{metric_name} | Update metric
[**time_series_data_aggregate**](./Metrics.md#time_series_data_aggregate) | **POST** /projects/{project_name}/time-series/aggregate | Aggregate metric data
[**time_series_data_create**](./Metrics.md#time_series_data_create) | **POST** /projects/{project_name}/time-series/data | Create metric data
[**time_series_data_list**](./Metrics.md#time_series_data_list) | **GET** /projects/{project_name}/time-series/data | List time series data
[**time_series_delete**](./Metrics.md#time_series_delete) | **DELETE** /projects/{project_name}/time-series/{time_series_id} | Delete time series
[**time_series_search**](./Metrics.md#time_series_search) | **GET** /projects/{project_name}/time-series/search | Search time series
[**organization_users_create**](./Organizations.md#organization_users_create) | **POST** /organizations/{organization_name}/users | Add a user to an organization
[**organization_users_delete**](./Organizations.md#organization_users_delete) | **DELETE** /organizations/{organization_name}/users/{user_id} | Delete a user from an organization
[**organization_users_get**](./Organizations.md#organization_users_get) | **GET** /organizations/{organization_name}/users/{user_id} | Get details of a user in an organization
[**organization_users_list**](./Organizations.md#organization_users_list) | **GET** /organizations/{organization_name}/users | List the users in an organization
[**organization_users_update**](./Organizations.md#organization_users_update) | **PATCH** /organizations/{organization_name}/users/{user_id} | Update details of a user in an organization
[**organizations_create**](./Organizations.md#organizations_create) | **POST** /organizations | Create organizations
[**organizations_get**](./Organizations.md#organizations_get) | **GET** /organizations/{organization_name} | Get details of an organization
[**organizations_list**](./Organizations.md#organizations_list) | **GET** /organizations | List organizations
[**organizations_resource_usage**](./Organizations.md#organizations_resource_usage) | **GET** /organizations/{organization_name}/resources | Get resource usage
[**organizations_update**](./Organizations.md#organizations_update) | **PATCH** /organizations/{organization_name} | Update details of an organization
[**organizations_usage_get**](./Organizations.md#organizations_usage_get) | **GET** /organizations/{organization_name}/usage | Get organization usage
[**batch_pipeline_requests_create**](./PipelineRequests.md#batch_pipeline_requests_create) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/requests/batch | Create a batch pipeline request
[**batch_pipeline_version_requests_create**](./PipelineRequests.md#batch_pipeline_version_requests_create) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/batch | Create a batch pipeline version request
[**pipeline_requests_batch_cancel**](./PipelineRequests.md#pipeline_requests_batch_cancel) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/requests/cancel | Cancel multiple pipeline requests
[**pipeline_requests_batch_delete**](./PipelineRequests.md#pipeline_requests_batch_delete) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/requests/delete | Delete multiple pipeline requests
[**pipeline_requests_batch_get**](./PipelineRequests.md#pipeline_requests_batch_get) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/requests/collect | Retrieve multiple pipeline requests
[**pipeline_requests_create**](./PipelineRequests.md#pipeline_requests_create) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/requests | Create a pipeline request
[**pipeline_requests_delete**](./PipelineRequests.md#pipeline_requests_delete) | **DELETE** /projects/{project_name}/pipelines/{pipeline_name}/requests/{request_id} | Delete a pipeline request
[**pipeline_requests_get**](./PipelineRequests.md#pipeline_requests_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/requests/{request_id} | Get a pipeline request
[**pipeline_requests_input_get**](./PipelineRequests.md#pipeline_requests_input_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/requests/{request_id}/input | Get a pipeline request input
[**pipeline_requests_list**](./PipelineRequests.md#pipeline_requests_list) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/requests | List pipeline requests
[**pipeline_requests_output_get**](./PipelineRequests.md#pipeline_requests_output_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/requests/{request_id}/output | Get a pipeline request output
[**pipeline_requests_update**](./PipelineRequests.md#pipeline_requests_update) | **PATCH** /projects/{project_name}/pipelines/{pipeline_name}/requests/{request_id} | Update a pipeline request
[**pipeline_version_object_requests_get**](./PipelineRequests.md#pipeline_version_object_requests_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/object-requests/{request_id} | Get an operator request
[**pipeline_version_object_requests_input_get**](./PipelineRequests.md#pipeline_version_object_requests_input_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/object-requests/{request_id}/input | Get an operator request input
[**pipeline_version_object_requests_output_get**](./PipelineRequests.md#pipeline_version_object_requests_output_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/object-requests/{request_id}/output | Get an operator request output
[**pipeline_version_requests_batch_cancel**](./PipelineRequests.md#pipeline_version_requests_batch_cancel) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/cancel | Cancel multiple pipeline version requests
[**pipeline_version_requests_batch_delete**](./PipelineRequests.md#pipeline_version_requests_batch_delete) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/delete | Delete multiple pipeline version requests
[**pipeline_version_requests_batch_get**](./PipelineRequests.md#pipeline_version_requests_batch_get) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/collect | Retrieve multiple pipeline version requests
[**pipeline_version_requests_create**](./PipelineRequests.md#pipeline_version_requests_create) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests | Create a pipeline version request
[**pipeline_version_requests_delete**](./PipelineRequests.md#pipeline_version_requests_delete) | **DELETE** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/{request_id} | Delete a pipeline version request
[**pipeline_version_requests_get**](./PipelineRequests.md#pipeline_version_requests_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/{request_id} | Get a pipeline version request
[**pipeline_version_requests_input_get**](./PipelineRequests.md#pipeline_version_requests_input_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/{request_id}/input | Get a pipeline request input
[**pipeline_version_requests_list**](./PipelineRequests.md#pipeline_version_requests_list) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests | List pipeline version requests
[**pipeline_version_requests_output_get**](./PipelineRequests.md#pipeline_version_requests_output_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/{request_id}/output | Get a pipeline request output
[**pipeline_version_requests_update**](./PipelineRequests.md#pipeline_version_requests_update) | **PATCH** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/requests/{request_id} | Update a pipeline version request
[**expressions_evaluate**](./Pipelines.md#expressions_evaluate) | **POST** /expressions/evaluate | Evaluate expression
[**pipeline_audit_events_list**](./Pipelines.md#pipeline_audit_events_list) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/audit | List audit events for a pipeline
[**pipeline_version_object_environment_variables_list**](./Pipelines.md#pipeline_version_object_environment_variables_list) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version}/objects/{name}/environment-variables | List pipeline object environment variables
[**pipeline_versions_create**](./Pipelines.md#pipeline_versions_create) | **POST** /projects/{project_name}/pipelines/{pipeline_name}/versions | Create pipeline versions
[**pipeline_versions_delete**](./Pipelines.md#pipeline_versions_delete) | **DELETE** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version} | Delete pipeline version
[**pipeline_versions_get**](./Pipelines.md#pipeline_versions_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version} | Get pipeline version
[**pipeline_versions_list**](./Pipelines.md#pipeline_versions_list) | **GET** /projects/{project_name}/pipelines/{pipeline_name}/versions | List pipeline versions
[**pipeline_versions_update**](./Pipelines.md#pipeline_versions_update) | **PATCH** /projects/{project_name}/pipelines/{pipeline_name}/versions/{version} | Update pipeline version
[**pipelines_create**](./Pipelines.md#pipelines_create) | **POST** /projects/{project_name}/pipelines | Create pipelines
[**pipelines_delete**](./Pipelines.md#pipelines_delete) | **DELETE** /projects/{project_name}/pipelines/{pipeline_name} | Delete a pipeline
[**pipelines_get**](./Pipelines.md#pipelines_get) | **GET** /projects/{project_name}/pipelines/{pipeline_name} | Get details of a pipeline
[**pipelines_list**](./Pipelines.md#pipelines_list) | **GET** /projects/{project_name}/pipelines | List pipelines
[**pipelines_update**](./Pipelines.md#pipelines_update) | **PATCH** /projects/{project_name}/pipelines/{pipeline_name} | Update a pipeline
[**project_users_create**](./ProjectUsers.md#project_users_create) | **POST** /projects/{project_name}/users | Add user to a project
[**project_users_delete**](./ProjectUsers.md#project_users_delete) | **DELETE** /projects/{project_name}/users/{user_id} | Delete user from a project
[**project_users_get**](./ProjectUsers.md#project_users_get) | **GET** /projects/{project_name}/users/{user_id} | Get user in a project
[**project_users_list**](./ProjectUsers.md#project_users_list) | **GET** /projects/{project_name}/users | List users in a project
[**user_group_users_create**](./ProjectUsers.md#user_group_users_create) | **POST** /projects/{project_name}/user-groups/{user_group_name}/users | Add user to a user group
[**user_group_users_delete**](./ProjectUsers.md#user_group_users_delete) | **DELETE** /projects/{project_name}/user-groups/{user_group_name}/users/{user_id} | Remove user from a user group
[**user_group_users_get**](./ProjectUsers.md#user_group_users_get) | **GET** /projects/{project_name}/user-groups/{user_group_name}/users/{user_id} | Get user in a user group
[**user_group_users_list**](./ProjectUsers.md#user_group_users_list) | **GET** /projects/{project_name}/user-groups/{user_group_name}/users | List users in a user group
[**user_groups_create**](./ProjectUsers.md#user_groups_create) | **POST** /projects/{project_name}/user-groups | Create user group
[**user_groups_delete**](./ProjectUsers.md#user_groups_delete) | **DELETE** /projects/{project_name}/user-groups/{user_group_name} | Delete user group
[**user_groups_get**](./ProjectUsers.md#user_groups_get) | **GET** /projects/{project_name}/user-groups/{user_group_name} | Get user group
[**user_groups_limits_list**](./ProjectUsers.md#user_groups_limits_list) | **GET** /projects/{project_name}/user-groups/{user_group_name}/limits | List limits of a user group
[**user_groups_list**](./ProjectUsers.md#user_groups_list) | **GET** /projects/{project_name}/user-groups | List user groups
[**user_groups_update**](./ProjectUsers.md#user_groups_update) | **PATCH** /projects/{project_name}/user-groups/{user_group_name} | Update user group
[**logs_list**](./Projects.md#logs_list) | **GET** /projects/{project_name}/logs | List logs for a project
[**project_audit_events_list**](./Projects.md#project_audit_events_list) | **GET** /projects/{project_name}/audit | List audit events in a project
[**project_environment_variables_create**](./Projects.md#project_environment_variables_create) | **POST** /projects/{project_name}/environment-variables | Create project environment variable
[**project_environment_variables_delete**](./Projects.md#project_environment_variables_delete) | **DELETE** /projects/{project_name}/environment-variables/{id} | Delete project environment variable
[**project_environment_variables_get**](./Projects.md#project_environment_variables_get) | **GET** /projects/{project_name}/environment-variables/{id} | Get project environment variable
[**project_environment_variables_list**](./Projects.md#project_environment_variables_list) | **GET** /projects/{project_name}/environment-variables | List project environment variables
[**project_environment_variables_update**](./Projects.md#project_environment_variables_update) | **PATCH** /projects/{project_name}/environment-variables/{id} | Update project environment variable
[**project_events_list**](./Projects.md#project_events_list) | **GET** /projects/{project_name}/events | List events in a project
[**project_requests_list**](./Projects.md#project_requests_list) | **GET** /projects/{project_name}/requests | List requests in project
[**projects_create**](./Projects.md#projects_create) | **POST** /projects | Create projects
[**projects_delete**](./Projects.md#projects_delete) | **DELETE** /projects/{project_name} | Delete a project
[**projects_get**](./Projects.md#projects_get) | **GET** /projects/{project_name} | Get details of a project
[**projects_list**](./Projects.md#projects_list) | **GET** /projects | List projects
[**projects_resource_usage**](./Projects.md#projects_resource_usage) | **GET** /projects/{project_name}/resources | List resource usage of a project
[**projects_update**](./Projects.md#projects_update) | **PATCH** /projects/{project_name} | Update a project
[**projects_usage_get**](./Projects.md#projects_usage_get) | **GET** /projects/{project_name}/usage | Get resource usage
[**quotas_list**](./Projects.md#quotas_list) | **GET** /projects/{project_name}/quotas | List quotas
[**request_schedules_create**](./RequestSchedules.md#request_schedules_create) | **POST** /projects/{project_name}/schedules | Create request schedules
[**request_schedules_delete**](./RequestSchedules.md#request_schedules_delete) | **DELETE** /projects/{project_name}/schedules/{schedule_name} | Delete a request schedule
[**request_schedules_get**](./RequestSchedules.md#request_schedules_get) | **GET** /projects/{project_name}/schedules/{schedule_name} | Get details of a request schedule
[**request_schedules_list**](./RequestSchedules.md#request_schedules_list) | **GET** /projects/{project_name}/schedules | List request schedules
[**request_schedules_update**](./RequestSchedules.md#request_schedules_update) | **PATCH** /projects/{project_name}/schedules/{schedule_name} | Update a request schedule
[**permissions_list**](./Roles.md#permissions_list) | **GET** /permissions | List the available permissions
[**role_assignments_create**](./Roles.md#role_assignments_create) | **POST** /projects/{project_name}/role-assignments | Assign role to user/object
[**role_assignments_delete**](./Roles.md#role_assignments_delete) | **DELETE** /projects/{project_name}/role-assignments/{id} | Delete role of user
[**role_assignments_get**](./Roles.md#role_assignments_get) | **GET** /projects/{project_name}/role-assignments/{id} | Get role assignment
[**role_assignments_per_object_list**](./Roles.md#role_assignments_per_object_list) | **GET** /projects/{project_name}/role-assignments | List roles on object/user
[**roles_create**](./Roles.md#roles_create) | **POST** /projects/{project_name}/roles | Create a custom role scoped in a project
[**roles_delete**](./Roles.md#roles_delete) | **DELETE** /projects/{project_name}/roles/{role_name} | Delete a role from a project
[**roles_get**](./Roles.md#roles_get) | **GET** /projects/{project_name}/roles/{role_name} | Get details of a role
[**roles_list**](./Roles.md#roles_list) | **GET** /projects/{project_name}/roles | List the available roles in a project
[**roles_update**](./Roles.md#roles_update) | **PATCH** /projects/{project_name}/roles/{role_name} | Update a role in a project
[**service_users_create**](./ServiceUsers.md#service_users_create) | **POST** /projects/{project_name}/service-users | Create a new service user
[**service_users_delete**](./ServiceUsers.md#service_users_delete) | **DELETE** /projects/{project_name}/service-users/{service_user_id} | Delete service user
[**service_users_get**](./ServiceUsers.md#service_users_get) | **GET** /projects/{project_name}/service-users/{service_user_id} | Retrieve details of a service user
[**service_users_list**](./ServiceUsers.md#service_users_list) | **GET** /projects/{project_name}/service-users | List service users
[**service_users_token**](./ServiceUsers.md#service_users_token) | **PUT** /projects/{project_name}/service-users/{service_user_id}/token | Reset the token of a service user
[**service_users_update**](./ServiceUsers.md#service_users_update) | **PATCH** /projects/{project_name}/service-users/{service_user_id} | Update service user details
[**services_concurrency_limit_create**](./Services.md#services_concurrency_limit_create) | **POST** /projects/{project_name}/services/{service_name}/concurrency-limits | Create services concurrency limit
[**services_concurrency_limit_delete**](./Services.md#services_concurrency_limit_delete) | **DELETE** /projects/{project_name}/services/{service_name}/concurrency-limits/{concurrency_limit_id} | Delete services concurrency limit
[**services_concurrency_limit_get**](./Services.md#services_concurrency_limit_get) | **GET** /projects/{project_name}/services/{service_name}/concurrency-limits/{concurrency_limit_id} | Get services concurrency limit
[**services_concurrency_limit_list**](./Services.md#services_concurrency_limit_list) | **GET** /projects/{project_name}/services/{service_name}/concurrency-limits | List services concurrency limits
[**services_concurrency_limit_update**](./Services.md#services_concurrency_limit_update) | **PATCH** /projects/{project_name}/services/{service_name}/concurrency-limits/{concurrency_limit_id} | Update services concurrency limit
[**services_create**](./Services.md#services_create) | **POST** /projects/{project_name}/services | Create service
[**services_delete**](./Services.md#services_delete) | **DELETE** /projects/{project_name}/services/{service_name} | Delete service
[**services_get**](./Services.md#services_get) | **GET** /projects/{project_name}/services/{service_name} | Get service
[**services_list**](./Services.md#services_list) | **GET** /projects/{project_name}/services | List services
[**services_priority_create**](./Services.md#services_priority_create) | **POST** /projects/{project_name}/services/{service_name}/priorities | Create services priority
[**services_priority_delete**](./Services.md#services_priority_delete) | **DELETE** /projects/{project_name}/services/{service_name}/priorities/{priority_id} | Delete services priority
[**services_priority_get**](./Services.md#services_priority_get) | **GET** /projects/{project_name}/services/{service_name}/priorities/{priority_id} | Get services priority
[**services_priority_list**](./Services.md#services_priority_list) | **GET** /projects/{project_name}/services/{service_name}/priorities | List services priorities
[**services_priority_update**](./Services.md#services_priority_update) | **PATCH** /projects/{project_name}/services/{service_name}/priorities/{priority_id} | Update services priority
[**services_rate_limit_create**](./Services.md#services_rate_limit_create) | **POST** /projects/{project_name}/services/{service_name}/rate-limits | Create services rate limit
[**services_rate_limit_delete**](./Services.md#services_rate_limit_delete) | **DELETE** /projects/{project_name}/services/{service_name}/rate-limits/{rate_limit_id} | Delete services rate limit
[**services_rate_limit_get**](./Services.md#services_rate_limit_get) | **GET** /projects/{project_name}/services/{service_name}/rate-limits/{rate_limit_id} | Get services rate limit
[**services_rate_limit_list**](./Services.md#services_rate_limit_list) | **GET** /projects/{project_name}/services/{service_name}/rate-limits | List services rate limits
[**services_rate_limit_update**](./Services.md#services_rate_limit_update) | **PATCH** /projects/{project_name}/services/{service_name}/rate-limits/{rate_limit_id} | Update services rate limit
[**services_status_get**](./Services.md#services_status_get) | **GET** /projects/{project_name}/services/{service_name}/status | Get the service status
[**services_update**](./Services.md#services_update) | **PATCH** /projects/{project_name}/services/{service_name} | Update service
[**services_usage_limit_create**](./Services.md#services_usage_limit_create) | **POST** /projects/{project_name}/services/{service_name}/usage-limits | Create services usage limit
[**services_usage_limit_delete**](./Services.md#services_usage_limit_delete) | **DELETE** /projects/{project_name}/services/{service_name}/usage-limits/{usage_limit_name} | Delete services usage limit
[**services_usage_limit_get**](./Services.md#services_usage_limit_get) | **GET** /projects/{project_name}/services/{service_name}/usage-limits/{usage_limit_name} | Get services usage limit
[**services_usage_limit_list**](./Services.md#services_usage_limit_list) | **GET** /projects/{project_name}/services/{service_name}/usage-limits | List services usage limits
[**services_usage_limit_periods_list**](./Services.md#services_usage_limit_periods_list) | **GET** /projects/{project_name}/services/{service_name}/usage-limits/{usage_limit_name}/usage | List services usage limit periods
[**services_usage_limit_update**](./Services.md#services_usage_limit_update) | **PATCH** /projects/{project_name}/services/{service_name}/usage-limits/{usage_limit_name} | Update services usage limit
[**service_status**](./Status.md#service_status) | **GET** /status | Service status
[**user_create**](./User.md#user_create) | **POST** /user | Create a new user
[**user_delete**](./User.md#user_delete) | **DELETE** /user | Delete user
[**user_get**](./User.md#user_get) | **GET** /user | Get user details
[**webhook_tests_create**](./Webhooks.md#webhook_tests_create) | **POST** /projects/{project_name}/webhooks-tests | Create webhook tests
[**webhook_tests_get**](./Webhooks.md#webhook_tests_get) | **GET** /projects/{project_name}/webhooks-tests/{test_id} | Get webhook test
[**webhooks_create**](./Webhooks.md#webhooks_create) | **POST** /projects/{project_name}/webhooks | Create webhooks
[**webhooks_delete**](./Webhooks.md#webhooks_delete) | **DELETE** /projects/{project_name}/webhooks/{webhook_name} | Delete a webhook
[**webhooks_get**](./Webhooks.md#webhooks_get) | **GET** /projects/{project_name}/webhooks/{webhook_name} | Get webhook
[**webhooks_list**](./Webhooks.md#webhooks_list) | **GET** /projects/{project_name}/webhooks | List webhooks
[**webhooks_update**](./Webhooks.md#webhooks_update) | **PATCH** /projects/{project_name}/webhooks/{webhook_name} | Update a webhook


# Example

- Use system environment variables
    ```python
    import ubiops

    # Set environment variables
    # - UBIOPS_API_TOKEN: "Token <YOUR_API_TOKEN>"
    # - UBIOPS_API_HOST: optional - default to "https://api.ubiops.com/v2"
    core_api = ubiops.CoreApi()

    api_response = core_api.service_status()
    print(api_response)

    # Close the connection
    core_api.api_client.close()
    ```

- Use authorization parameters
    ```python
    import ubiops

    configuration = ubiops.Configuration()
    # Configure API token authorization
    configuration.api_key['Authorization'] = "Token <YOUR_API_TOKEN>"
    # Defining host is optional and default to "https://api.ubiops.com/v2"
    configuration.host = "https://api.ubiops.com/v2"

    api_client = ubiops.ApiClient(configuration)
    core_api = ubiops.CoreApi(api_client)

    api_response = core_api.service_status()
    print(api_response)

    # Close the connection
    api_client.close()
    ```
