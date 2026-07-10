# zenodo-cli

> A simple Python CLI for uploading files to Zenodo

Just a simple CLI I wrote in Python using Typer and Requests.
Uploading to Zenodo is not that difficult, but every time I got confused how to get the "Bucket IDs" from the "Deposit IDs" many of the existing tools required.
Not sure if I will maintain this, will probably forget about it again lol

## Usage

- create a Zenodo token with write access:
- grab the *deposit id* of your deposit: `https://zenodo.org/records/{DEPOSIT_ID}`

```sh
# set ZENODO_TOKEN as env var
read -s ZENODO_TOKEN
export ZENODO_TOKEN

# upload your file to zenodo
zenodo-cli upload $YOUR_FILE_PATH $DEPOSIT_ID
```

## Setup

- clone this repository
- install zenodo-cli via uv or pip

```sh
# via uv
uv sync

# via pip
pip install -e .
```

## Related

- https://developers.zenodo.org/
- https://github.com/jhpoelen/zenodo-upload
- https://github.com/cthoyt/zenodo-client
- https://github.com/openscm/openscm-zenodo
