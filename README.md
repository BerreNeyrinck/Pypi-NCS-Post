# NCS Post

A lightweight Python client for sending POST requests with JSON payloads.

## Installation

```bash
pip install -i https://test.pypi.org/simple/ NCSPost-BN
```

## Usage

```python
from ncspost import httpReqObject

client = httpReqObject()
response = client.post(
    url="http://your-server:8080/endpoint",
    JsonFileLocation="/path/to/payload.json"
)
```

`post()` returns the response as a parsed JSON object, or `None` if the request fails.

## Parameters

| Parameter | Description |
|---|---|
| `url` | The endpoint to POST to |
| `JsonFileLocation` | Absolute path to a `.json` file to use as the request body |

## Requirements

- Python 3.x
- `requests`

## License

MIT