# Project_users

All URIs are relative to *https://api.ubiops.com/v2*

Method | HTTP request | Description
------------- | ------------- | -------------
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


# **project_users_create**
> ProjectUserList project_users_create(project_name, data)

Add user to a project

## Description
Add a user to a project. The user making the request must be admin of the organization. The user can later be assigned roles in the project, such as project-admin, project-viewer etc.

### Required Parameters

- `user_id`: UUID of the user

## Request Examples

```
{
  "user_id": "bd3e25a3-f77a-4cb5-92df-a7e614106e95"
}
```

### Response Structure
Details of the added user

- `id`: Unique identifier for the user (UUID)
- `email`: Email of the user
- `name`: Name of the user
- `surname`: Surname of the user

## Response Examples

```
{
  "id": "332d7432-2742-4177-99a9-139e91e0110c",
  "email": "test@example.com",
  "name": "user",
  "surname": "name"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
data = ubiops.ProjectUserCreate() # ProjectUserCreate

# Add user to a project
api_response = core_api.project_users_create(project_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **data** | [**ProjectUserCreate**](./models/ProjectUserCreate.md) | 

### Return type

[**ProjectUserList**](./models/ProjectUserList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **project_users_delete**
> project_users_delete(project_name, user_id)

Delete user from a project

## Description
Delete a user from a project. The user making the request must be admin of the organization.

**When a user is deleted from a project, all his roles defined in the scope of the project are also deleted.**

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_id = 'user_id_example' # str

# Delete user from a project
core_api.project_users_delete(project_name, user_id)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_id** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **project_users_get**
> ProjectUserList project_users_get(project_name, user_id)

Get user in a project

## Description
Get the details of a user in a project. The user making the request must also be a project user.

### Response Structure
Details of the user

- `id`: Unique identifier for the user (UUID)
- `email`: Email of the user
- `name`: Name of the user
- `surname`: Surname of the user

## Response Examples

```
{
  "id": "332d7432-2742-4177-99a9-139e91e0110c",
  "email": "test@example.com",
  "name": "user",
  "surname": "name"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_id = 'user_id_example' # str

# Get user in a project
api_response = core_api.project_users_get(project_name, user_id)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_id** | **str** | 

### Return type

[**ProjectUserList**](./models/ProjectUserList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **project_users_list**
> list[ProjectUserList] project_users_list(project_name, user_type=user_type)

List users in a project

## Description
List users and their details in a project. The user making the request must also be a project user.

### Response Structure
List of users

- `id`: Unique identifier for the user (UUID)
- `email`: Email of the user
- `name`: Name of the user
- `surname`: Surname of the user

## Response Examples

```
[
  {
    "id": "54977bc3-2c3b-4d8f-97c7-aff89a95bf21",
    "email": "user@example.com",
    "name": "user",
    "surname": "name"
  },
  {
    "id": "abe2e406-fae5-4bcf-a3bc-956d756e4ecb",
    "email": "user2@example.com",
    "name": "user",
    "surname": "name"
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_type = 'user_type_example' # str (optional)

# List users in a project
api_response = core_api.project_users_list(project_name, user_type=user_type)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_type** | **str** | [optional] 

### Return type

[**list[ProjectUserList]**](./models/ProjectUserList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_group_users_create**
> UserGroupUserDetail user_group_users_create(project_name, user_group_name, data)

Add user to a user group

## Description
Add a user of the project to a user group

### Required Parameters

- `user_id`: UUID of the user

## Request Examples

```
{
  "user_id": "332d7432-2742-4177-99a9-139e91e0110c"
}
```

### Response Structure
Details of the user

- `id`: Unique identifier for the user (UUID)
- `email`: Email of the user
- `name`: Name of the user
- `surname`: Surname of the user

## Response Examples

```
{
  "id": "332d7432-2742-4177-99a9-139e91e0110c",
  "email": "test@example.com",
  "name": "user",
  "surname": "name"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str
data = ubiops.UserGroupUserCreate() # UserGroupUserCreate

# Add user to a user group
api_response = core_api.user_group_users_create(project_name, user_group_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 
 **data** | [**UserGroupUserCreate**](./models/UserGroupUserCreate.md) | 

### Return type

[**UserGroupUserDetail**](./models/UserGroupUserDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_group_users_delete**
> user_group_users_delete(project_name, user_group_name, user_id)

Remove user from a user group

## Description
Remove a user from a user group. The user is not removed from the project.

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str
user_id = 'user_id_example' # str

# Remove user from a user group
core_api.user_group_users_delete(project_name, user_group_name, user_id)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 
 **user_id** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_group_users_get**
> UserGroupUserDetail user_group_users_get(project_name, user_group_name, user_id)

Get user in a user group

## Description
Get the details of a user in a user group

### Response Structure
Details of the user

- `id`: Unique identifier for the user (UUID)
- `email`: Email of the user
- `name`: Name of the user
- `surname`: Surname of the user

## Response Examples

```
{
  "id": "332d7432-2742-4177-99a9-139e91e0110c",
  "email": "test@example.com",
  "name": "user",
  "surname": "name"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str
user_id = 'user_id_example' # str

# Get user in a user group
api_response = core_api.user_group_users_get(project_name, user_group_name, user_id)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 
 **user_id** | **str** | 

### Return type

[**UserGroupUserDetail**](./models/UserGroupUserDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_group_users_list**
> list[UserGroupUserDetail] user_group_users_list(project_name, user_group_name, limit=limit, offset=offset)

List users in a user group

## Description
List the users in a user group

### Optional Parameters
The following parameters should be given as query parameters:

- `limit`: The maximum number of users returned, default is 100 and at most 250
- `offset`: The number of users to skip, default is 0

### Response Structure
A list of users

- `id`: Unique identifier for the user (UUID)
- `email`: Email of the user
- `name`: Name of the user
- `surname`: Surname of the user

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str
limit = 56 # int (optional)
offset = 56 # int (optional)

# List users in a user group
api_response = core_api.user_group_users_list(project_name, user_group_name, limit=limit, offset=offset)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 
 **limit** | **int** | [optional] 
 **offset** | **int** | [optional] 

### Return type

[**list[UserGroupUserDetail]**](./models/UserGroupUserDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_groups_create**
> UserGroupDetail user_groups_create(project_name, data)

Create user group

## Description
Create a user group in a project

### Required Parameters

- `name`: Name of the user group. It is unique within a project.

### Optional Parameters

- `description`: Description of the user group

## Request Examples

```
{
  "name": "user-group-1",
  "description": "Users with reserved capacity"
}
```

### Response Structure
Details of the user group

- `id`: Unique identifier for the user group (UUID)
- `name`: Name of the user group
- `description`: Description of the user group
- `user_count`: Number of users in the user group
- `creation_date`: The date when the user group was created
- `last_updated`: The date when the user group was last updated

## Response Examples

```
{
  "id": "903ccd12-81d1-46e1-9ac9-b9d70af118de",
  "name": "user-group-1",
  "description": "Users with reserved capacity",
  "user_count": 2,
  "creation_date": "2026-10-27T10:00:00.000000Z",
  "last_updated": "2026-10-27T10:00:00.000000Z"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
data = ubiops.UserGroupCreate() # UserGroupCreate

# Create user group
api_response = core_api.user_groups_create(project_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **data** | [**UserGroupCreate**](./models/UserGroupCreate.md) | 

### Return type

[**UserGroupDetail**](./models/UserGroupDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_groups_delete**
> user_groups_delete(project_name, user_group_name)

Delete user group

## Description
Delete a user group from a project. The users in the group are not deleted from the project.

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str

# Delete user group
core_api.user_groups_delete(project_name, user_group_name)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 

### Return type

void (empty response body)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_groups_get**
> UserGroupDetail user_groups_get(project_name, user_group_name)

Get user group

## Description
Get the details of a user group in a project

### Response Structure
Details of the user group

- `id`: Unique identifier for the user group (UUID)
- `name`: Name of the user group
- `description`: Description of the user group
- `user_count`: Number of users in the user group
- `creation_date`: The date when the user group was created
- `last_updated`: The date when the user group was last updated

## Response Examples

```
{
  "id": "903ccd12-81d1-46e1-9ac9-b9d70af118de",
  "name": "user-group-1",
  "description": "Users with reserved capacity",
  "user_count": 2,
  "creation_date": "2026-10-27T10:00:00.000000Z",
  "last_updated": "2026-10-27T10:00:00.000000Z"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str

# Get user group
api_response = core_api.user_groups_get(project_name, user_group_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 

### Return type

[**UserGroupDetail**](./models/UserGroupDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_groups_limits_list**
> list[UserGroupLimitsList] user_groups_limits_list(project_name, user_group_name)

List limits of a user group

## Description
List the services on which a user group has a rate limit, concurrency limit, priority or usage limits

### Response Structure
A list of services

- `service`: Name of the service
- `rate_limit`: Rate limit of the user group on the service, or null if not set
- `concurrency_limit`: Concurrency limit of the user group on the service, or null if not set
- `priority`: Priority of the user group on the service, or null if not set
- `usage_limits`: Usage limits of the user group on the service. A user group can have multiple usage limits on a service.
    - `name`: Name of the usage limit
    - `metric`: Name of the metric of the usage limit
    - `period_type`: Type of the period, `fixed` or `variable`
    - `period_unit`: Unit of the period
    - `period_quantity`: Number of units in the period
    - `limit`: Maximum usage in a period

## Response Examples

```
[
  {
    "service": "service-1",
    "rate_limit": 1000,
    "concurrency_limit": null,
    "priority": 1,
    "usage_limits": [
      {
        "name": "daily-tokens",
        "metric": "custom.output_tokens",
        "period_type": "fixed",
        "period_unit": "day",
        "period_quantity": 1,
        "limit": 100000.0
      }
    ]
  }
]
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str

# List limits of a user group
api_response = core_api.user_groups_limits_list(project_name, user_group_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 

### Return type

[**list[UserGroupLimitsList]**](./models/UserGroupLimitsList.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_groups_list**
> list[UserGroupDetail] user_groups_list(project_name)

List user groups

## Description
List the user groups in a project

### Response Structure
A list of user groups

- `id`: Unique identifier for the user group (UUID)
- `name`: Name of the user group
- `description`: Description of the user group
- `user_count`: Number of users in the user group
- `creation_date`: The date when the user group was created
- `last_updated`: The date when the user group was last updated

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str

# List user groups
api_response = core_api.user_groups_list(project_name)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 

### Return type

[**list[UserGroupDetail]**](./models/UserGroupDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

# **user_groups_update**
> UserGroupDetail user_groups_update(project_name, user_group_name, data)

Update user group

## Description
Update the name or description of a user group

### Optional Parameters

- `name`: New name for the user group
- `description`: New description for the user group

## Request Examples

```
{
  "description": "Users with best-effort capacity"
}
```

### Response Structure
Details of the user group

- `id`: Unique identifier for the user group (UUID)
- `name`: Name of the user group
- `description`: Description of the user group
- `user_count`: Number of users in the user group
- `creation_date`: The date when the user group was created
- `last_updated`: The date when the user group was last updated

## Response Examples

```
{
  "id": "903ccd12-81d1-46e1-9ac9-b9d70af118de",
  "name": "user-group-1",
  "description": "Users with reserved capacity",
  "user_count": 2,
  "creation_date": "2026-10-27T10:00:00.000000Z",
  "last_updated": "2026-10-27T10:00:00.000000Z"
}
```

### Example

Initialize [**core_api**](./CoreApi.md#example) using your credentials.

```python
project_name = 'project_name_example' # str
user_group_name = 'user_group_name_example' # str
data = ubiops.UserGroupUpdate() # UserGroupUpdate

# Update user group
api_response = core_api.user_groups_update(project_name, user_group_name, data)
print(api_response)
```

### Parameters


Name | Type | Notes
------------- | ------------- | -------------
 **project_name** | **str** | 
 **user_group_name** | **str** | 
 **data** | [**UserGroupUpdate**](./models/UserGroupUpdate.md) | 

### Return type

[**UserGroupDetail**](./models/UserGroupDetail.md)

### Authorization

[API token](https://ubiops.com/docs/organizations/service-users)

[[Back to top]](#)

