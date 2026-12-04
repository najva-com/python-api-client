# Najva api client

Simple Python client for the Najva notification API.

## Install

```bash
pip install requests
```

## Usage

```python
from najva_api_client.najva import Najva

client = Najva()
client.apikey = "your-api-key"
client.token = "your-token"

print(client.get_segments())
print(client.get_onesignal_accounts())
```

Set `NAJVA_API_KEY` and `NAJVA_TOKEN` to run the example in `najva.py`.

## Tests

```bash
python -m unittest discover -s tests -t .
```
