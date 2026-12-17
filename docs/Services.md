# Services

All URIs are relative to *https://api.ubiops.com/v2*

Method | HTTP request | Description
------------- | ------------- | -------------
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


# **services_concurrency_limit_create**
> ServicesUserConcurrencyLimitList services_concurrency_limit_create(project_name, service_name, data)

Create services concurrency limit

## Description
Create a concurrency limit for a user or user group for a service. A concurrency limit of a user group applies to each member separately. When a user has multiple concurrency limits on a service, the highest one applies.

### Required Parameters

- `user_id` or `user_group`: Unique identifier for the user (UUID) or name of the user group. Exactly one of them must be given.
- `limit`: Concurrency limit

## Request Examples

```
{
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "limit": 10
}
```


```
{
  "user_group": "fixed",
  "limit": 20
}
```

### Response Structure

- `id`: Unique identifier for the concurrency limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a concurrency limit of a user group
- `user_email`: Email of the user, or `null` for a concurrency limit of a user group
- `user_group`: Name of the user group, or `null` for a concurrency limit of a user. The concurrency limit applies to each member separately.
- `limit`: Concurrency limit

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "limit": 10
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUserConcurrencyLimitCreate() # ServicesUserConcurrencyLimitCreate

# Create services concurrency limit
api_response = core_api.services_concurrency_limit_create(project_name, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUserConcurrencyLimitCreate**](./models/ServicesUserConcurrencyLimitCreate.md) | 

### Return type

[**ServicesUserConcurrencyLimitList**](./models/ServicesUserConcurrencyLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_concurrency_limit_delete**
> services_concurrency_limit_delete(project_name, concurrency_limit_id, service_name)

Delete services concurrency limit

## Description
Delete a concurrency limit of a user or user group for a service

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
concurrency_limit_id = 'concurrency_limit_id_example' # str
service_name = 'service_name_example' # str

# Delete services concurrency limit
core_api.services_concurrency_limit_delete(project_name, concurrency_limit_id, service_name)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **concurrency_limit_id** | **str** | 
 **service_name** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_concurrency_limit_get**
> ServicesUserConcurrencyLimitList services_concurrency_limit_get(project_name, concurrency_limit_id, service_name)

Get services concurrency limit

## Description
Get a concurrency limit of a user or user group for a service

### Response Structure

- `id`: Unique identifier for the concurrency limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a concurrency limit of a user group
- `user_email`: Email of the user, or `null` for a concurrency limit of a user group
- `user_group`: Name of the user group, or `null` for a concurrency limit of a user. The concurrency limit applies to each member separately.
- `limit`: Concurrency limit

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "limit": 10
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
concurrency_limit_id = 'concurrency_limit_id_example' # str
service_name = 'service_name_example' # str

# Get services concurrency limit
api_response = core_api.services_concurrency_limit_get(project_name, concurrency_limit_id, service_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **concurrency_limit_id** | **str** | 
 **service_name** | **str** | 

### Return type

[**ServicesUserConcurrencyLimitList**](./models/ServicesUserConcurrencyLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_concurrency_limit_list**
> list[ServicesUserConcurrencyLimitList] services_concurrency_limit_list(project_name, service_name, user_id=user_id, user_group=user_group)

List services concurrency limits

## Description
List the concurrency limits of users and user groups for a service in a project

### Optional Parameters
The following parameters should be given as query parameters:

- `user_id`: Only return the concurrency limits of this user (UUID)
- `user_group`: Only return the concurrency limits of this user group

### Response Structure

- `id`: Unique identifier for the concurrency limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a concurrency limit of a user group
- `user_email`: Email of the user, or `null` for a concurrency limit of a user group
- `user_group`: Name of the user group, or `null` for a concurrency limit of a user. The concurrency limit applies to each member separately.
- `limit`: Concurrency limit

## Response Examples

```
[
  {
    "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
    "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
    "user_email": "user@example.com",
    "user_group": null,
    "limit": 10
  },
  {
    "id": "d43e4594-cb34-411c-92c3-3118373862f4",
    "user_id": null,
    "user_email": null,
    "user_group": "fixed",
    "limit": 20
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
user_id = 'user_id_example' # str (optional)
user_group = 'user_group_example' # str (optional)

# List services concurrency limits
api_response = core_api.services_concurrency_limit_list(project_name, service_name, user_id=user_id, user_group=user_group)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **user_id** | **str** | [optional] 
 **user_group** | **str** | [optional] 

### Return type

[**list[ServicesUserConcurrencyLimitList]**](./models/ServicesUserConcurrencyLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_concurrency_limit_update**
> ServicesUserConcurrencyLimitList services_concurrency_limit_update(project_name, concurrency_limit_id, service_name, data)

Update services concurrency limit

## Description
Update a concurrency limit of a user or user group for a service

### Optional Parameters

- `limit`: Concurrency limit

## Request Examples

```
{
  "limit": 10
}
```

### Response Structure

- `id`: Unique identifier for the concurrency limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a concurrency limit of a user group
- `user_email`: Email of the user, or `null` for a concurrency limit of a user group
- `user_group`: Name of the user group, or `null` for a concurrency limit of a user. The concurrency limit applies to each member separately.
- `limit`: Concurrency limit

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "limit": 10
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
concurrency_limit_id = 'concurrency_limit_id_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUserConcurrencyLimitUpdate() # ServicesUserConcurrencyLimitUpdate

# Update services concurrency limit
api_response = core_api.services_concurrency_limit_update(project_name, concurrency_limit_id, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **concurrency_limit_id** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUserConcurrencyLimitUpdate**](./models/ServicesUserConcurrencyLimitUpdate.md) | 

### Return type

[**ServicesUserConcurrencyLimitList**](./models/ServicesUserConcurrencyLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_create**
> ServiceDetail services_create(project_name, data)

Create service

## Description
Create a service in a project

### Required Parameters

- `name`: Name of the service
- `deployment`: Deployment of the service. Only relevant for `standard` services.
- `version`: Version of the service. If not provided, the default version of the deployment is used. Only relevant for `standard` services.
- `port`: Usage depends on `type`. For `standard` services it's the target port on the instances of the deployment that the UbiOps-managed service routes traffic to. For `kubernetes_imported` services it's the target port of the already-existing imported Kubernetes Service that traffic is proxied to directly.

### Optional Parameters

- `description`: Description of the service
- `labels`: Dictionary containing key/value pairs where key indicates the label and value is the corresponding value of that label
- `authentication_required`: Whether authentication is required on this service
- `authentication_method_token_enabled`: Whether authentication with a token is enabled
- `authentication_header_pass_through`: Whether authentication headers should be passed to the service when requests are made
- `request_logging_excluded_paths`: A regex to exclude paths when storing requests
- `request_logging_excluded_extensions`: A list of file extensions to exclude when storing requests
- `metrics`: A list of metrics to record for requests to the service. Each item contains the name of a custom `metric` or of the default metric `services.input_tokens` or `services.output_tokens`, the `source`, a `selector` pointing to a field in the JSON response (e.g. `usage.completion_tokens`) and the `labels` to record the metric with (`service_id`, `user_id`, `user_group_id` and/or `model_name`). The `model_name` label is read from the `model` field in the JSON response.
- `rate_limit`: Rate limit per minute for the entire service
- `rate_limit_user_default`: Default rate limit per minute for the service per user
- `concurrency_limit`: Concurrency limit for the entire service
- `concurrency_limit_user_default`: Default concurrency limit for the service per user
- `queue_timeout`: Maximum time in seconds a request may wait in the queue when the concurrency limit is reached. Must be larger than 0.
- `type`: Type of the service, either `standard` or `kubernetes_imported`. Defaults to `standard`.
- `cache_aware_llm_routing`: Whether cache-aware LLM routing should be enabled for this service. Can only be enabled for `standard` services.
- `imported_name`: Name of the pre-installed Kubernetes Service to import. Only relevant for `kubernetes_imported` services.
- `imported_namespace`: Namespace of the pre-installed Kubernetes Service to import. Only relevant for `kubernetes_imported` services.
- `imported_cluster_domain`: Cluster domain of the pre-installed Kubernetes Service to import. Only relevant for `kubernetes_imported` services.

## Request Examples

```
{
  "name": "service-1",
  "deployment": "deployment-1",
  "version": "v1",
  "port": 8080,
  "description": "",
  "labels": {},
  "authentication_required": true,
  "authentication_method_token_enabled": true,
  "request_logging_excluded_paths": "(health|status)$",
  "request_logging_excluded_extensions": ["svg", "tar"],
  "metrics": [
    {
      "metric": "custom.output_tokens",
      "source": "response_body",
      "selector": "usage.completion_tokens",
      "labels": ["service_id", "user_id"]
    }
  ],
  "rate_limit": 3000,
  "rate_limit_user_default": 1000,
  "concurrency_limit": 100,
  "concurrency_limit_user_default": 50,
  "queue_timeout": 5.0,
  "type": "standard",
  "cache_aware_llm_routing": false
}
```

### Response Structure

- `id`: Unique identifier for the service (UUID)
- `name`: Name of the service
- `deployment`: Deployment of the service. Only relevant for `standard` services.
- `version`: Version of the service. If null, the default version of the deployment is used. Only relevant for `standard` services.
- `port`: Usage depends on `type`. For `standard` services it's the target port on the instances of the deployment that the UbiOps-managed service routes traffic to. For `kubernetes_imported` services it's the target port of the already-existing imported Kubernetes Service that traffic is proxied to directly.
- `time_created`: The date when the service was created
- `time_updated`: The date when the service was last updated
- `description`: Description of the service
- `labels`: Dictionary containing key/value pairs where key indicates the label and value is the corresponding value of that label
- `authentication_required`: Whether authentication is required on this service
- `authentication_method_token_enabled`: Whether authentication with a token is enabled
- `authentication_header_pass_through`: Whether authentication headers should be passed to the service when requests are made
- `request_logging_excluded_paths`: A regex to exclude paths when storing requests
- `request_logging_excluded_extensions`: A list of file extensions to exclude when storing requests
- `metrics`: A list of metrics to record for requests to the service
- `rate_limit`: Rate limit per minute for the entire service
- `rate_limit_user_default`: Default rate limit per minute for the service per user
- `concurrency_limit`: Concurrency limit for the entire service
- `concurrency_limit_user_default`: Default concurrency limit for the service per user
- `queue_timeout`: Maximum time in seconds a request may wait in the queue when the concurrency limit is reached
- `type`: Type of the service, either `standard` or `kubernetes_imported`
- `cache_aware_llm_routing`: Whether cache-aware LLM routing is enabled for this service
- `imported_name`: Name of the imported Kubernetes Service
- `imported_namespace`: Namespace of the imported Kubernetes Service
- `imported_cluster_domain`: Cluster domain of the imported Kubernetes Service
- `imported_scheme`: Scheme used to reach the imported Kubernetes Service
- `endpoint`: Service endpoint URL

## Response Examples

```
{
  "id": "4d13288f-9ac1-4dff-85da-fe48238a4dff",
  "name": "service-1",
  "deployment": "deployment-1",
  "version": "v1",
  "port": 8080,
  "time_created": "2025-10-09T12:38:10.060537Z",
  "time_updated": "2025-10-09T12:38:10.060537Z",
  "description": "",
  "labels": {},
  "authentication_required": true,
  "authentication_method_token_enabled": true,
  "authentication_header_pass_through": false,
  "request_logging_excluded_paths": "(health|status)$",
  "request_logging_excluded_extensions": ["svg", "tar"],
  "metrics": [
    {
      "metric": "custom.output_tokens",
      "source": "response_body",
      "selector": "usage.completion_tokens",
      "labels": ["service_id", "user_id"]
    }
  ],
  "rate_limit": 3000,
  "rate_limit_user_default": 1000,
  "concurrency_limit": 100,
  "concurrency_limit_user_default": 50,
  "queue_timeout": 5.0,
  "type": "standard",
  "cache_aware_llm_routing": false,
  "imported_name": null,
  "imported_namespace": null,
  "imported_cluster_domain": null,
  "imported_scheme": null,
  "endpoint": "https://4d13288f-9ac1-4dff-85da-fe48238a4dff.services.ubiops.com"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
data = ubiops.ServiceCreate() # ServiceCreate

# Create service
api_response = core_api.services_create(project_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **data** | [**ServiceCreate**](./models/ServiceCreate.md) | 

### Return type

[**ServiceDetail**](./models/ServiceDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_delete**
> services_delete(project_name, service_name)

Delete service

## Description
Delete a service

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str

# Delete service
core_api.services_delete(project_name, service_name)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_get**
> ServiceDetail services_get(project_name, service_name)

Get service

## Description
Get the details of a service

### Response Structure

- `id`: Unique identifier for the service (UUID)
- `name`: Name of the service
- `deployment`: Deployment of the service. Only relevant for `standard` services.
- `version`: Version of the service. If null, the default version of the deployment is used. Only relevant for `standard` services.
- `port`: Usage depends on `type`. For `standard` services it's the target port on the instances of the deployment that the UbiOps-managed service routes traffic to. For `kubernetes_imported` services it's the target port of the already-existing imported Kubernetes Service that traffic is proxied to directly.
- `time_created`: The date when the service was created
- `time_updated`: The date when the service was last updated
- `description`: Description of the service
- `labels`: Dictionary containing key/value pairs where key indicates the label and value is the corresponding value of that label
- `authentication_required`: Whether authentication is required on this service
- `authentication_method_token_enabled`: Whether authentication with a token is enabled
- `authentication_header_pass_through`: Whether authentication headers should be passed to the service when requests are made
- `request_logging_excluded_paths`: A regex to exclude paths when storing requests
- `request_logging_excluded_extensions`: A list of file extensions to exclude when storing requests
- `metrics`: A list of metrics to record for requests to the service
- `rate_limit`: Rate limit per minute for the entire service
- `rate_limit_user_default`: Default rate limit per minute for the service per user
- `concurrency_limit`: Concurrency limit for the entire service
- `concurrency_limit_user_default`: Default concurrency limit for the service per user
- `queue_timeout`: Maximum time in seconds a request may wait in the queue when the concurrency limit is reached
- `type`: Type of the service, either `standard` or `kubernetes_imported`
- `cache_aware_llm_routing`: Whether cache-aware LLM routing is enabled for this service
- `imported_name`: Name of the imported Kubernetes Service
- `imported_namespace`: Namespace of the imported Kubernetes Service
- `imported_cluster_domain`: Cluster domain of the imported Kubernetes Service
- `imported_scheme`: Scheme used to reach the imported Kubernetes Service
- `endpoint`: Service endpoint URL

## Response Examples

```
{
  "id": "4d13288f-9ac1-4dff-85da-fe48238a4dff",
  "name": "service-1",
  "deployment": "deployment-1",
  "version": "v1",
  "port": 8080,
  "time_created": "2025-10-09T12:38:10.060537Z",
  "time_updated": "2025-10-09T12:38:10.060537Z",
  "description": "",
  "labels": {},
  "authentication_required": true,
  "authentication_method_token_enabled": true,
  "authentication_header_pass_through": false,
  "request_logging_excluded_paths": "(health|status)$",
  "request_logging_excluded_extensions": ["svg", "tar"],
  "metrics": [
    {
      "metric": "custom.output_tokens",
      "source": "response_body",
      "selector": "usage.completion_tokens",
      "labels": ["service_id", "user_id"]
    }
  ],
  "rate_limit": 3000,
  "rate_limit_user_default": 1000,
  "concurrency_limit": 100,
  "concurrency_limit_user_default": 50,
  "queue_timeout": 5.0,
  "type": "standard",
  "cache_aware_llm_routing": false,
  "imported_name": null,
  "imported_namespace": null,
  "imported_cluster_domain": null,
  "imported_scheme": null,
  "endpoint": "https://4d13288f-9ac1-4dff-85da-fe48238a4dff.services.ubiops.com"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str

# Get service
api_response = core_api.services_get(project_name, service_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 

### Return type

[**ServiceDetail**](./models/ServiceDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_list**
> list[ServiceList] services_list(project_name, labels=labels, deployment_version_ids=deployment_version_ids)

List services

## Description
List services in a project

### Optional Parameters

- `labels`: Filter on labels of the services. Should be given in the format 'label:label_value'. Separate multiple label-pairs with a comma (,). Services that have at least one of the labels in the filter are returned. This parameter should be given as query parameter.
- `deployment_version_ids`: Filter on deployment version of the services. Separate multiple deployment version IDs with a comma (,). This parameter should be given as query parameter.

### Response Structure
A list of services

- `id`: Unique identifier for the service (UUID)
- `name`: Name of the service
- `deployment`: Deployment of the service. Only relevant for `standard` services.
- `version`: Version of the service. If null, the default version of the deployment is used. Only relevant for `standard` services.
- `port`: Usage depends on `type`. For `standard` services it's the target port on the instances of the deployment that the UbiOps-managed service routes traffic to. For `kubernetes_imported` services it's the target port of the already-existing imported Kubernetes Service that traffic is proxied to directly.
- `time_created`: Date when the service was created
- `time_updated`: Date when the service was last updated
- `labels`: Dictionary containing key/value pairs where key indicates the label and value is the corresponding value of that label
- `authentication_required`: Whether authentication is required on this service
- `type`: Type of the service, either `standard` or `kubernetes_imported`
- `cache_aware_llm_routing`: Whether cache-aware LLM routing is enabled for this service

## Response Examples

```
[
  {
    "id": "4d13288f-9ac1-4dff-85da-fe48238a4dff",
    "name": "service-1",
    "deployment": "deployment-1",
    "version": "v1",
    "port": 8080,
    "time_created": "2025-10-09T12:38:10.060537Z",
    "time_updated": "2025-10-09T12:38:10.060537Z",
    "labels": {},
    "authentication_required": true,
    "type": "standard",
    "cache_aware_llm_routing": false
  },
  {
    "id": "3fe73d04-b0d8-4701-acf9-73525591fe1b",
    "name": "service-2",
    "deployment": "deployment-2",
    "version": "v1",
    "port": 3000,
    "time_created": "2025-10-10T08:01:24.010482Z",
    "time_updated": "2025-10-10T08:01:24.010482Z",
    "labels": {"type": "service"},
    "authentication_required": true,
    "type": "standard",
    "cache_aware_llm_routing": false
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
labels = "label1:value1,label2:value2" # str (optional)
deployment_version_ids = 'deployment_version_ids_example' # str (optional)

# List services
api_response = core_api.services_list(project_name, labels=labels, deployment_version_ids=deployment_version_ids)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **labels** | **str** | [optional] 
 **deployment_version_ids** | **str** | [optional] 

### Return type

[**list[ServiceList]**](./models/ServiceList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_priority_create**
> ServicesUserPriorityList services_priority_create(project_name, service_name, data)

Create services priority

## Description
Create a priority for a user or user group for a service. A priority of a user group applies to each member separately. When a user has multiple priorities on a service, the highest one applies.

### Required Parameters

- `user_id` or `user_group`: Unique identifier for the user (UUID) or name of the user group. Exactly one of them must be given.
- `priority`: Priority of the requests, from 0 (highest) to 4 (lowest)

## Request Examples

```
{
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "priority": 1
}
```


```
{
  "user_group": "fixed",
  "priority": 3
}
```

### Response Structure

- `id`: Unique identifier for the priority (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a priority of a user group
- `user_email`: Email of the user, or `null` for a priority of a user group
- `user_group`: Name of the user group, or `null` for a priority of a user. The priority applies to each member separately.
- `priority`: Priority of the requests, from 0 (highest) to 4 (lowest)

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "priority": 1
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUserPriorityCreate() # ServicesUserPriorityCreate

# Create services priority
api_response = core_api.services_priority_create(project_name, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUserPriorityCreate**](./models/ServicesUserPriorityCreate.md) | 

### Return type

[**ServicesUserPriorityList**](./models/ServicesUserPriorityList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_priority_delete**
> services_priority_delete(project_name, priority_id, service_name)

Delete services priority

## Description
Delete a priority of a user or user group for a service

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
priority_id = 'priority_id_example' # str
service_name = 'service_name_example' # str

# Delete services priority
core_api.services_priority_delete(project_name, priority_id, service_name)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **priority_id** | **str** | 
 **service_name** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_priority_get**
> ServicesUserPriorityList services_priority_get(project_name, priority_id, service_name)

Get services priority

## Description
Get a priority of a user or user group for a service

### Response Structure

- `id`: Unique identifier for the priority (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a priority of a user group
- `user_email`: Email of the user, or `null` for a priority of a user group
- `user_group`: Name of the user group, or `null` for a priority of a user. The priority applies to each member separately.
- `priority`: Priority of the requests, from 0 (highest) to 4 (lowest)

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "priority": 1
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
priority_id = 'priority_id_example' # str
service_name = 'service_name_example' # str

# Get services priority
api_response = core_api.services_priority_get(project_name, priority_id, service_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **priority_id** | **str** | 
 **service_name** | **str** | 

### Return type

[**ServicesUserPriorityList**](./models/ServicesUserPriorityList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_priority_list**
> list[ServicesUserPriorityList] services_priority_list(project_name, service_name, user_id=user_id, user_group=user_group)

List services priorities

## Description
List the priorities of users and user groups for a service in a project

### Optional Parameters
The following parameters should be given as query parameters:

- `user_id`: Only return the priorities of this user (UUID)
- `user_group`: Only return the priorities of this user group

### Response Structure

- `id`: Unique identifier for the priority (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a priority of a user group
- `user_email`: Email of the user, or `null` for a priority of a user group
- `user_group`: Name of the user group, or `null` for a priority of a user. The priority applies to each member separately.
- `priority`: Priority of the requests, from 0 (highest) to 4 (lowest)

## Response Examples

```
[
  {
    "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
    "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
    "user_email": "user@example.com",
    "user_group": null,
    "priority": 1
  },
  {
    "id": "d43e4594-cb34-411c-92c3-3118373862f4",
    "user_id": null,
    "user_email": null,
    "user_group": "fixed",
    "priority": 3
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
user_id = 'user_id_example' # str (optional)
user_group = 'user_group_example' # str (optional)

# List services priorities
api_response = core_api.services_priority_list(project_name, service_name, user_id=user_id, user_group=user_group)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **user_id** | **str** | [optional] 
 **user_group** | **str** | [optional] 

### Return type

[**list[ServicesUserPriorityList]**](./models/ServicesUserPriorityList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_priority_update**
> ServicesUserPriorityList services_priority_update(project_name, priority_id, service_name, data)

Update services priority

## Description
Update a priority of a user or user group for a service

### Optional Parameters

- `priority`: Priority of the requests, from 0 (highest) to 4 (lowest)

## Request Examples

```
{
  "priority": 1
}
```

### Response Structure

- `id`: Unique identifier for the priority (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a priority of a user group
- `user_email`: Email of the user, or `null` for a priority of a user group
- `user_group`: Name of the user group, or `null` for a priority of a user. The priority applies to each member separately.
- `priority`: Priority of the requests, from 0 (highest) to 4 (lowest)

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "priority": 1
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
priority_id = 'priority_id_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUserPriorityUpdate() # ServicesUserPriorityUpdate

# Update services priority
api_response = core_api.services_priority_update(project_name, priority_id, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **priority_id** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUserPriorityUpdate**](./models/ServicesUserPriorityUpdate.md) | 

### Return type

[**ServicesUserPriorityList**](./models/ServicesUserPriorityList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_rate_limit_create**
> ServicesUserRateLimitList services_rate_limit_create(project_name, service_name, data)

Create services rate limit

## Description
Create a rate limit for a user or user group for a service. A rate limit of a user group applies to each member separately. When a user has multiple rate limits on a service, the highest one applies.

### Required Parameters

- `user_id` or `user_group`: Unique identifier for the user (UUID) or name of the user group. Exactly one of them must be given.
- `limit`: Rate limit per minute

## Request Examples

```
{
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "limit": 2000
}
```


```
{
  "user_group": "fixed",
  "limit": 3000
}
```

### Response Structure

- `id`: Unique identifier for the rate limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a rate limit of a user group
- `user_email`: Email of the user, or `null` for a rate limit of a user group
- `user_group`: Name of the user group, or `null` for a rate limit of a user. The rate limit applies to each member separately.
- `limit`: Rate limit per minute

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "limit": 2000
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUserRateLimitCreate() # ServicesUserRateLimitCreate

# Create services rate limit
api_response = core_api.services_rate_limit_create(project_name, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUserRateLimitCreate**](./models/ServicesUserRateLimitCreate.md) | 

### Return type

[**ServicesUserRateLimitList**](./models/ServicesUserRateLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_rate_limit_delete**
> services_rate_limit_delete(project_name, rate_limit_id, service_name)

Delete services rate limit

## Description
Delete a rate limit of a user or user group for a service

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
rate_limit_id = 'rate_limit_id_example' # str
service_name = 'service_name_example' # str

# Delete services rate limit
core_api.services_rate_limit_delete(project_name, rate_limit_id, service_name)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **rate_limit_id** | **str** | 
 **service_name** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_rate_limit_get**
> ServicesUserRateLimitList services_rate_limit_get(project_name, rate_limit_id, service_name)

Get services rate limit

## Description
Get a rate limit of a user or user group for a service

### Response Structure

- `id`: Unique identifier for the rate limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a rate limit of a user group
- `user_email`: Email of the user, or `null` for a rate limit of a user group
- `user_group`: Name of the user group, or `null` for a rate limit of a user. The rate limit applies to each member separately.
- `limit`: Rate limit per minute

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "limit": 2000
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
rate_limit_id = 'rate_limit_id_example' # str
service_name = 'service_name_example' # str

# Get services rate limit
api_response = core_api.services_rate_limit_get(project_name, rate_limit_id, service_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **rate_limit_id** | **str** | 
 **service_name** | **str** | 

### Return type

[**ServicesUserRateLimitList**](./models/ServicesUserRateLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_rate_limit_list**
> list[ServicesUserRateLimitList] services_rate_limit_list(project_name, service_name, user_id=user_id, user_group=user_group)

List services rate limits

## Description
List the rate limits of users and user groups for a service in a project

### Optional Parameters
The following parameters should be given as query parameters:

- `user_id`: Only return the rate limits of this user (UUID)
- `user_group`: Only return the rate limits of this user group

### Response Structure

- `id`: Unique identifier for the rate limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a rate limit of a user group
- `user_email`: Email of the user, or `null` for a rate limit of a user group
- `user_group`: Name of the user group, or `null` for a rate limit of a user. The rate limit applies to each member separately.
- `limit`: Rate limit per minute

## Response Examples

```
[
  {
    "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
    "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
    "user_email": "user@example.com",
    "user_group": null,
    "limit": 2000
  },
  {
    "id": "d43e4594-cb34-411c-92c3-3118373862f4",
    "user_id": null,
    "user_email": null,
    "user_group": "fixed",
    "limit": 3000
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
user_id = 'user_id_example' # str (optional)
user_group = 'user_group_example' # str (optional)

# List services rate limits
api_response = core_api.services_rate_limit_list(project_name, service_name, user_id=user_id, user_group=user_group)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **user_id** | **str** | [optional] 
 **user_group** | **str** | [optional] 

### Return type

[**list[ServicesUserRateLimitList]**](./models/ServicesUserRateLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_rate_limit_update**
> ServicesUserRateLimitList services_rate_limit_update(project_name, rate_limit_id, service_name, data)

Update services rate limit

## Description
Update a rate limit of a user or user group for a service

### Optional Parameters

- `limit`: Rate limit per minute

## Request Examples

```
{
  "limit": 2000
}
```

### Response Structure

- `id`: Unique identifier for the rate limit (UUID)
- `user_id`: Unique identifier for the user (UUID), or `null` for a rate limit of a user group
- `user_email`: Email of the user, or `null` for a rate limit of a user group
- `user_group`: Name of the user group, or `null` for a rate limit of a user. The rate limit applies to each member separately.
- `limit`: Rate limit per minute

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
  "user_email": "user@example.com",
  "user_group": null,
  "limit": 2000
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
rate_limit_id = 'rate_limit_id_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUserRateLimitUpdate() # ServicesUserRateLimitUpdate

# Update services rate limit
api_response = core_api.services_rate_limit_update(project_name, rate_limit_id, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **rate_limit_id** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUserRateLimitUpdate**](./models/ServicesUserRateLimitUpdate.md) | 

### Return type

[**ServicesUserRateLimitList**](./models/ServicesUserRateLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_status_get**
> ServiceStatus services_status_get(project_name, service_name)

Get the service status

## Description
Get the status of a service. Not available for services with `type` `kubernetes_imported`, since UbiOps does not manage
the underlying Kubernetes Service for those.

### Response Structure

- `id`: Unique identifier for the service (UUID)
- `ready`: Boolean indicating if the service is ready or not
- `instances_ready`: Number of ready instances

## Response Examples

```
{
  "id": "4d13288f-9ac1-4dff-85da-fe48238a4dff",
  "ready": true,
  "instances_ready": 2
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str

# Get the service status
api_response = core_api.services_status_get(project_name, service_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 

### Return type

[**ServiceStatus**](./models/ServiceStatus.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_update**
> ServiceDetail services_update(project_name, service_name, data)

Update service

## Description
Update a service in a project

### Optional Parameters

- `name`: Name of the service
- `deployment`: Deployment of the service. Only relevant for `standard` services.
- `version`: Version of the service. If null, the default version of the deployment is used. Only relevant for `standard` services.
- `port`: Usage depends on `type`. For `standard` services it's the target port on the instances of the deployment that the UbiOps-managed service routes traffic to. For `kubernetes_imported` services it's the target port of the already-existing imported Kubernetes Service that traffic is proxied to directly.
- `description`: Description of the service
- `labels`: Dictionary containing key/value pairs where key indicates the label and value is the corresponding value of that label
- `authentication_required`: Whether authentication is required on this service
- `authentication_method_token_enabled`: Whether authentication with a token is enabled
- `authentication_header_pass_through`: Whether authentication headers should be passed to the service when requests are made
- `request_logging_excluded_paths`: A regex to exclude paths when storing requests
- `request_logging_excluded_extensions`: A list of file extensions to exclude when storing requests
- `metrics`: A list of metrics to record for requests to the service. Each item contains the name of a custom `metric` or of the default metric `services.input_tokens` or `services.output_tokens`, the `source`, a `selector` pointing to a field in the JSON response (e.g. `usage.completion_tokens`) and the `labels` to record the metric with (`service_id`, `user_id`, `user_group_id` and/or `model_name`). The `model_name` label is read from the `model` field in the JSON response.
- `rate_limit`: Rate limit per minute for the entire service
- `rate_limit_user_default`: Default rate limit per minute for the service per user
- `concurrency_limit`: Concurrency limit for the entire service
- `concurrency_limit_user_default`: Default concurrency limit for the service per user
- `queue_timeout`: Maximum time in seconds a request may wait in the queue when the concurrency limit is reached. Must be larger than 0.
- `type`: Type of the service, either `standard` or `kubernetes_imported`
- `cache_aware_llm_routing`: Whether cache-aware LLM routing should be enabled for this service. Can only be enabled for `standard` services.
- `imported_name`: Name of the pre-installed Kubernetes Service to import. Only relevant for `kubernetes_imported` services.
- `imported_namespace`: Namespace of the pre-installed Kubernetes Service to import. Only relevant for `kubernetes_imported` services.
- `imported_cluster_domain`: Cluster domain of the pre-installed Kubernetes Service to import. Only relevant for `kubernetes_imported` services.

## Request Examples

```
{
  "name": "service-1",
  "deployment": "deployment-1",
  "version": "v1",
  "port": 8080,
  "description": "",
  "labels": {},
  "authentication_required": true,
  "authentication_method_token_enabled": true,
  "request_logging_excluded_paths": "(health|status)$",
  "request_logging_excluded_extensions": ["svg", "tar"],
  "metrics": [
    {
      "metric": "custom.output_tokens",
      "source": "response_body",
      "selector": "usage.completion_tokens",
      "labels": ["service_id", "user_id"]
    }
  ],
  "rate_limit": 3000,
  "rate_limit_user_default": 1000,
  "concurrency_limit": 100,
  "concurrency_limit_user_default": 50,
  "queue_timeout": 5.0,
  "cache_aware_llm_routing": false
}
```

### Response Structure

- `id`: Unique identifier for the service (UUID)
- `name`: Name of the service
- `deployment`: Deployment of the service. Only relevant for `standard` services.
- `version`: Version of the service. If null, the default version of the deployment is used. Only relevant for `standard` services.
- `port`: Usage depends on `type`. For `standard` services it's the target port on the instances of the deployment that the UbiOps-managed service routes traffic to. For `kubernetes_imported` services it's the target port of the already-existing imported Kubernetes Service that traffic is proxied to directly.
- `time_created`: The date when the service was created
- `time_updated`: The date when the service was last updated
- `description`: Description of the service
- `labels`: Dictionary containing key/value pairs where key indicates the label and value is the corresponding value of that label
- `authentication_required`: Whether authentication is required on this service
- `authentication_method_token_enabled`: Whether authentication with a token is enabled
- `authentication_header_pass_through`: Whether authentication headers should be passed to the service when requests are made
- `request_logging_excluded_paths`: A regex to exclude paths when storing requests
- `request_logging_excluded_extensions`: A list of file extensions to exclude when storing requests
- `metrics`: A list of metrics to record for requests to the service
- `rate_limit`: Rate limit per minute for the entire service
- `rate_limit_user_default`: Default rate limit per minute for the service per user
- `concurrency_limit`: Concurrency limit for the entire service
- `concurrency_limit_user_default`: Default concurrency limit for the service per user
- `queue_timeout`: Maximum time in seconds a request may wait in the queue when the concurrency limit is reached
- `type`: Type of the service, either `standard` or `kubernetes_imported`
- `cache_aware_llm_routing`: Whether cache-aware LLM routing is enabled for this service
- `imported_name`: Name of the imported Kubernetes Service
- `imported_namespace`: Namespace of the imported Kubernetes Service
- `imported_cluster_domain`: Cluster domain of the imported Kubernetes Service
- `imported_scheme`: Scheme used to reach the imported Kubernetes Service
- `endpoint`: Service endpoint URL

## Response Examples

```
{
  "id": "4d13288f-9ac1-4dff-85da-fe48238a4dff",
  "name": "service-1",
  "deployment": "deployment-1",
  "version": "v1",
  "port": 8080,
  "time_created": "2025-10-09T12:38:10.060537Z",
  "time_updated": "2025-10-09T12:38:10.060537Z",
  "description": "",
  "labels": {},
  "authentication_required": true,
  "authentication_method_token_enabled": true,
  "authentication_header_pass_through": false,
  "request_logging_excluded_paths": "(health|status)$",
  "request_logging_excluded_extensions": ["svg", "tar"],
  "metrics": [
    {
      "metric": "custom.output_tokens",
      "source": "response_body",
      "selector": "usage.completion_tokens",
      "labels": ["service_id", "user_id"]
    }
  ],
  "rate_limit": 3000,
  "rate_limit_user_default": 1000,
  "concurrency_limit": 100,
  "concurrency_limit_user_default": 50,
  "queue_timeout": 5.0,
  "type": "standard",
  "cache_aware_llm_routing": false,
  "imported_name": null,
  "imported_namespace": null,
  "imported_cluster_domain": null,
  "imported_scheme": null,
  "endpoint": "https://4d13288f-9ac1-4dff-85da-fe48238a4dff.services.ubiops.com"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServiceUpdate() # ServiceUpdate

# Update service
api_response = core_api.services_update(project_name, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServiceUpdate**](./models/ServiceUpdate.md) | 

### Return type

[**ServiceDetail**](./models/ServiceDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_usage_limit_create**
> ServicesUsageLimitList services_usage_limit_create(project_name, service_name, data)

Create services usage limit

## Description
Create a usage limit for a user or for each member of a user group on a service. Once a user reaches the limit, requests to the service are rejected until the period expires. All usage limits that apply to a user are enforced. A user or user group can have one usage limit per metric and period on a service.

### Required Parameters

- `name`: Name of the usage limit, unique per service
- `metric`: Name of a delta metric with the labels `user_id` and `service_id`. Only data recorded with exactly these two labels counts towards the limit.
- `period_type`: `fixed` or `variable`
- `period_unit`: `hour`, `day`, `week`, `month` or `year`
- `period_quantity`: Number of units in the period, must be 1 for a fixed period. The period can be at most 1 year.
- `limit`: Maximum total value of the metric for a user in one period, at least 0.5
- `user_id`: UUID of a user of the project. Either `user_id` or `user_group` should be passed.
- `user_group`: name of a user group in the project. Either `user_id` or `user_group` should be passed.

## Request Examples

```
{
  "name": "daily-output-tokens",
  "metric": "custom.output_tokens",
  "user_group": "vast",
  "period_type": "fixed",
  "period_unit": "day",
  "period_quantity": 1,
  "limit": 100000
}
```

### Response Structure

- `id`: Unique identifier for the usage limit (UUID)
- `name`: Name of the usage limit, unique per service
- `metric`: Name of the metric that is limited
- `period_type`: Type of the period: `fixed` (aligned to the start of the unit in UTC) or `variable` (starting at the first usage of a user)
- `period_unit`: Unit of the period: `hour`, `day`, `week`, `month` or `year`
- `period_quantity`: Number of units in the period
- `limit`: Maximum total value of the metric for a user in one period
- `user_id`: Unique identifier for the user (UUID), or `null` for a limit on a user group
- `user_email`: Email of the user, or `null` for a limit on a user group
- `user_group`: Name of the user group, or `null` for a limit on a user. The limit applies to each member separately.
- `creation_date`: Time the usage limit was created

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "name": "daily-output-tokens",
  "metric": "custom.output_tokens",
  "period_type": "fixed",
  "period_unit": "day",
  "period_quantity": 1,
  "limit": 100000.0,
  "user_id": null,
  "user_email": null,
  "user_group": "vast",
  "creation_date": "2026-11-04T10:00:00.000000Z"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
data = ubiops.ServicesUsageLimitCreate() # ServicesUsageLimitCreate

# Create services usage limit
api_response = core_api.services_usage_limit_create(project_name, service_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **data** | [**ServicesUsageLimitCreate**](./models/ServicesUsageLimitCreate.md) | 

### Return type

[**ServicesUsageLimitList**](./models/ServicesUsageLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_usage_limit_delete**
> services_usage_limit_delete(project_name, service_name, usage_limit_name)

Delete services usage limit

## Description
Delete a usage limit of a service

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
usage_limit_name = 'usage_limit_name_example' # str

# Delete services usage limit
core_api.services_usage_limit_delete(project_name, service_name, usage_limit_name)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **usage_limit_name** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_usage_limit_get**
> ServicesUsageLimitList services_usage_limit_get(project_name, service_name, usage_limit_name)

Get services usage limit

## Description
Get a usage limit of a service

### Response Structure

- `id`: Unique identifier for the usage limit (UUID)
- `name`: Name of the usage limit, unique per service
- `metric`: Name of the metric that is limited
- `period_type`: Type of the period: `fixed` (aligned to the start of the unit in UTC) or `variable` (starting at the first usage of a user)
- `period_unit`: Unit of the period: `hour`, `day`, `week`, `month` or `year`
- `period_quantity`: Number of units in the period
- `limit`: Maximum total value of the metric for a user in one period
- `user_id`: Unique identifier for the user (UUID), or `null` for a limit on a user group
- `user_email`: Email of the user, or `null` for a limit on a user group
- `user_group`: Name of the user group, or `null` for a limit on a user. The limit applies to each member separately.
- `creation_date`: Time the usage limit was created

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "name": "daily-output-tokens",
  "metric": "custom.output_tokens",
  "period_type": "fixed",
  "period_unit": "day",
  "period_quantity": 1,
  "limit": 100000.0,
  "user_id": null,
  "user_email": null,
  "user_group": "vast",
  "creation_date": "2026-11-04T10:00:00.000000Z"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
usage_limit_name = 'usage_limit_name_example' # str

# Get services usage limit
api_response = core_api.services_usage_limit_get(project_name, service_name, usage_limit_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **usage_limit_name** | **str** | 

### Return type

[**ServicesUsageLimitList**](./models/ServicesUsageLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_usage_limit_list**
> list[ServicesUsageLimitList] services_usage_limit_list(project_name, service_name, user_id=user_id, user_group=user_group, metric=metric)

List services usage limits

## Description
List the usage limits of a service in a project

### Optional Parameters
The following parameters should be given as query parameters:

- `user_id`: Only return the limits of this user (UUID)
- `user_group`: Only return the limits of this user group
- `metric`: Only return the limits on this metric

### Response Structure

- `id`: Unique identifier for the usage limit (UUID)
- `name`: Name of the usage limit, unique per service
- `metric`: Name of the metric that is limited
- `period_type`: Type of the period: `fixed` (aligned to the start of the unit in UTC) or `variable` (starting at the first usage of a user)
- `period_unit`: Unit of the period: `hour`, `day`, `week`, `month` or `year`
- `period_quantity`: Number of units in the period
- `limit`: Maximum total value of the metric for a user in one period
- `user_id`: Unique identifier for the user (UUID), or `null` for a limit on a user group
- `user_email`: Email of the user, or `null` for a limit on a user group
- `user_group`: Name of the user group, or `null` for a limit on a user. The limit applies to each member separately.
- `creation_date`: Time the usage limit was created

## Response Examples

```
[
  {
    "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
    "name": "daily-output-tokens",
    "metric": "custom.output_tokens",
    "period_type": "fixed",
    "period_unit": "day",
    "period_quantity": 1,
    "limit": 100000.0,
    "user_id": null,
    "user_email": null,
    "user_group": "vast",
    "creation_date": "2026-11-04T10:00:00.000000Z"
  },
  {
    "id": "d43e4594-cb34-411c-92c3-3118373862f4",
    "name": "monthly-output-tokens",
    "metric": "custom.output_tokens",
    "period_type": "variable",
    "period_unit": "month",
    "period_quantity": 1,
    "limit": 2000000.0,
    "user_id": "9294f470-ef0c-4778-ad81-6c54e93b3533",
    "user_email": "user@example.com",
    "user_group": null,
    "creation_date": "2026-11-04T11:00:00.000000Z"
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
user_id = 'user_id_example' # str (optional)
user_group = 'user_group_example' # str (optional)
metric = 'metric_example' # str (optional)

# List services usage limits
api_response = core_api.services_usage_limit_list(project_name, service_name, user_id=user_id, user_group=user_group, metric=metric)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **user_id** | **str** | [optional] 
 **user_group** | **str** | [optional] 
 **metric** | **str** | [optional] 

### Return type

[**list[ServicesUsageLimitList]**](./models/ServicesUsageLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_usage_limit_periods_list**
> list[UsageLimitPeriodList] services_usage_limit_periods_list(project_name, service_name, usage_limit_name, user_id=user_id, user_email=user_email, start_date=start_date, end_date=end_date, limit=limit, offset=offset)

List services usage limit periods

## Description
List the usage of a usage limit, one item per user and period, sorted by value in descending order.
Without `start_date` and `end_date`, only the current periods are returned.

### Optional Parameters
The following parameters should be given as query parameters:

- `user_id`: Only return the periods of this user (UUID)
- `user_email`: Only return the periods of users whose email contains this value, case-insensitive
- `start_date`: Only return the periods that end after this date, in ISO 8601 format
- `end_date`: Only return the periods that start before this date, in ISO 8601 format
- `limit`: The maximum number of periods returned, default is 100 and at most 250
- `offset`: The number of periods to skip, default is 0

### Response Structure
A list of periods with the following fields:

- `user_id`: Unique identifier for the user (UUID)
- `user_email`: Email of the user, or `null` if the user no longer exists
- `period_start`: Start of the period
- `period_end`: End of the period
- `value`: Total value of the metric for the user in the period
- `limit`: The limit as currently configured, also for periods in the past

## Response Examples

```
[
  {
    "user_id": "6f1c8a4e-73b4-4e8b-9c0a-2d0f7e1b5a91",
    "user_email": "user@example.com",
    "period_start": "2026-11-04T00:00:00Z",
    "period_end": "2026-11-05T00:00:00Z",
    "value": 64000.0,
    "limit": 100000.0
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
usage_limit_name = 'usage_limit_name_example' # str
user_id = 'user_id_example' # str (optional)
user_email = 'user_email_example' # str (optional)
start_date = str(datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')) # datetime (optional)
end_date = str(datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')) # datetime (optional)
limit = 56 # int (optional)
offset = 56 # int (optional)

# List services usage limit periods
api_response = core_api.services_usage_limit_periods_list(project_name, service_name, usage_limit_name, user_id=user_id, user_email=user_email, start_date=start_date, end_date=end_date, limit=limit, offset=offset)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **usage_limit_name** | **str** | 
 **user_id** | **str** | [optional] 
 **user_email** | **str** | [optional] 
 **start_date** | **datetime** | [optional] 
 **end_date** | **datetime** | [optional] 
 **limit** | **int** | [optional] 
 **offset** | **int** | [optional] 

### Return type

[**list[UsageLimitPeriodList]**](./models/UsageLimitPeriodList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **services_usage_limit_update**
> ServicesUsageLimitList services_usage_limit_update(project_name, service_name, usage_limit_name, data)

Update services usage limit

## Description
Update the name and/or limit of a usage limit. To change the metric, period or user (group), delete the usage limit and
create a new one.

### Optional Parameters

- `name`: New name of the usage limit
- `limit`: New limit, at least 0.5

## Request Examples

```
{
  "limit": 200000
}
```

### Response Structure

- `id`: Unique identifier for the usage limit (UUID)
- `name`: Name of the usage limit, unique per service
- `metric`: Name of the metric that is limited
- `period_type`: Type of the period: `fixed` (aligned to the start of the unit in UTC) or `variable` (starting at the first usage of a user)
- `period_unit`: Unit of the period: `hour`, `day`, `week`, `month` or `year`
- `period_quantity`: Number of units in the period
- `limit`: Maximum total value of the metric for a user in one period
- `user_id`: Unique identifier for the user (UUID), or `null` for a limit on a user group
- `user_email`: Email of the user, or `null` for a limit on a user group
- `user_group`: Name of the user group, or `null` for a limit on a user. The limit applies to each member separately.
- `creation_date`: Time the usage limit was created

## Response Examples


```
{
  "id": "03af4bed-3819-45b8-b161-56f6afd2353e",
  "name": "daily-output-tokens",
  "metric": "custom.output_tokens",
  "period_type": "fixed",
  "period_unit": "day",
  "period_quantity": 1,
  "limit": 100000.0,
  "user_id": null,
  "user_email": null,
  "user_group": "vast",
  "creation_date": "2026-11-04T10:00:00.000000Z"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
service_name = 'service_name_example' # str
usage_limit_name = 'usage_limit_name_example' # str
data = ubiops.ServicesUsageLimitUpdate() # ServicesUsageLimitUpdate

# Update services usage limit
api_response = core_api.services_usage_limit_update(project_name, service_name, usage_limit_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **service_name** | **str** | 
 **usage_limit_name** | **str** | 
 **data** | [**ServicesUsageLimitUpdate**](./models/ServicesUsageLimitUpdate.md) | 

### Return type

[**ServicesUsageLimitList**](./models/ServicesUsageLimitList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

