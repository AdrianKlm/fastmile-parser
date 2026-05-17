# fastmile-parser

Shared Nokia FastMile parser package.

[![PyPI](https://img.shields.io/pypi/v/fastmile-parser.svg)](https://pypi.org/project/fastmile-parser/)
[![Python](https://img.shields.io/pypi/pyversions/fastmile-parser.svg)](https://pypi.org/project/fastmile-parser/)

## What it does

- fetches `https://<router>/status.php`
- parses the status page into typed snapshot models
- preserves the exact field set used by `fastmile-api`

## Install

```bash
pip install fastmile-parser
```

Requires Python 3.11 or newer.

## Usage

```python
from fastmile_parser.router_client import RouterClient
from fastmile_parser.scraper import parse_snapshot

html = RouterClient("192.168.0.1").fetch_status_html()
snapshot = parse_snapshot(html)
```

`RouterClient` always uses HTTPS and skips certificate verification, which matches the FastMile router's self-signed setup.

## Models

- `Snapshot.device` - router identity and firmware data
- `Snapshot.apns` - active APN entries
- `Snapshot.data.eth` - Ethernet traffic counters
- `Snapshot.data.lte` - LTE traffic counters
- `Snapshot.lte` - carrier aggregation and radio signal data

## Publishing

- PyPI package: `fastmile-parser`
- Current release series: semantic versioning
- Source: `https://github.com/AdrianKlm/fastmile-parser`
