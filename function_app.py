# function_app.py
import azure.functions as func
import datetime
import json
import logging

app = func.FunctionApp()


import logging


# GET Example
@app.route(route="hello", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def hello(req: func.HttpRequest) -> func.HttpResponse:

    name = req.params.get("name", "Guest")

    return func.HttpResponse(
        f"Hello {name}! Welcome to Azure Functions."
    )


# POST Example
@app.route(route="greet", methods=["POST"], auth_level=func.AuthLevel.ANONYMOUS)
def greet(req: func.HttpRequest) -> func.HttpResponse:

    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            "Invalid JSON",
            status_code=400
        )

    name = body.get("name", "Guest")
    company = body.get("company", "IBM")

    return func.HttpResponse(
        f"Hello {name}, Welcome to {company}!"
    )


import os
import base64
from azure.storage.blob import BlobServiceClient

connection_string = os.getenv("STORAGE_CONNECTION_STRING")

blob_service_client = BlobServiceClient.from_connection_string(
    connection_string
)


@app.route(
    route="upload",
    methods=["POST"],
    auth_level=func.AuthLevel.ANONYMOUS
)
def upload(req: func.HttpRequest) -> func.HttpResponse:

    try:

        # Get uploaded file
        uploaded_file = req.files["file"]

        file_name = uploaded_file.filename

        blob_client = blob_service_client.get_blob_client(
            container="infosoc-ai-assistant-files",
            blob=file_name
        )

        blob_client.upload_blob(
            uploaded_file.stream.read(),
            overwrite=True
        )

        return func.HttpResponse(
            f"{file_name} uploaded successfully.",
            status_code=200
        )

    except Exception as ex:

        return func.HttpResponse(
            str(ex),
            status_code=500
        )
    

@app.route(route="status", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def status(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(
        f"Service is running."
    )