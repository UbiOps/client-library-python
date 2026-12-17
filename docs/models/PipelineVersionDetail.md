# PipelineVersionDetail

## Properties
Name | Type | Notes
------------ | ------------- | -------------
**id** | **str** | [optional] [readonly]
**version** | **str** |
**default** | **bool** | [optional]
**pipeline** | **str** |
**description** | **str** | [optional]
**labels** | **dict(str, str)** | [optional]
**creation_date** | **datetime** | [optional]
**last_updated** | **datetime** | [optional]
**request_retention_time** | **int** | [optional]
**request_retention_mode** | **str** |
**maximum_concurrent_requests** | **int** | [optional]
**metadata** | **str** or **dict(str, str)** | [optional]
**objects** | [**list[PipelineVersionObjectList]**](PipelineVersionObjectList.md) | [optional]
**attachments** | [**list[AttachmentsList]**](AttachmentsList.md) | [optional]


