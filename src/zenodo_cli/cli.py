#!/usr/bin/env python3

import typer
import re

import os
import logging
import requests
import json

from pathlib import Path
from typing import Any, Annotated

app = typer.Typer()
logger = logging.getLogger(__name__)

TOKEN_VAR = "ZENODO_TOKEN"
ZENODO_API = "https://zenodo.org/api"


def build_headers(token: str):
    return {'Authorization': f'Bearer {token}'}


def print_json(data):
    print(json.dumps(data, indent=4))


def get_deposits_data(token: str) -> Any:
    """Get the deposit id for a given record id."""
    headers = build_headers(token)
    r = requests.get(f"{ZENODO_API}/deposit/depositions", headers=headers)
    r.raise_for_status()
    data = r.json()

    logger.debug(data)

    return data


def get_deposit_data(deposit_id: str, token: str) -> Any:
    headers = build_headers(token)
    r = requests.get(f"{ZENODO_API}/deposit/depositions/{deposit_id}", headers=headers)
    r.raise_for_status()

    data = r.json()

    return data


@app.command()
def get_deposit(deposit_id: str, pretty: bool = True, token: Annotated[str, typer.Argument(envvar=TOKEN_VAR)] = None):
    """Show deposit info."""
    logger.info("get deposit info")
    data = get_deposit_data(deposit_id, token)

    if not pretty:
        print(data)
    else:
        print_json(data)

    return data


def get_bucket_id(deposit_id: str, token: str) -> str:
    data = get_deposit_data(deposit_id, token)

    bucket_pattern = r"https://zenodo.org/api/files/(.*)"
    bucket_link = data["links"]["bucket"]

    match = re.match(bucket_pattern, bucket_link)
    bucket_id = match.group(1)
    return bucket_id


@app.command()
def get_bucket(deposit_id: str, token: Annotated[str, typer.Argument(envvar=TOKEN_VAR)] = None) -> str:
    """Get a deposit's bucket id."""
    logger.info("getting bucket id")
    bucket_id = get_bucket_id(deposit_id, token)

    print(bucket_id)

    return bucket_id


@app.command()
def upload(path: Path, deposit_id: str, filename: str = None, token: Annotated[str, typer.Argument(envvar=TOKEN_VAR)] = None):
    """Upload an artifact to Zenodo."""
    if filename is None:
        filename = path.name

    logger.info(f"upload artifact as file {filename}")

    bucket_id = get_bucket_id(deposit_id, token)

    headers = build_headers(token)
    url = f"https://zenodo.org/api/files/{bucket_id}/{filename}"

    print(f"start uploading file {filename}")

    with open(path, "rb") as fp:
        r = requests.put(url, data=fp, headers=headers)

    r.raise_for_status()

    print("upload finished!")

    data = r.json()
    logger.debug(data)

    return data


@app.callback()
def main(verbose: bool = False):
    if verbose:
        logging.basicConfig(level=logging.DEBUG)


if __name__ == "__main__":
    app()
