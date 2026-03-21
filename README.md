# Weather-API

A Python program that fetches and displays the current weather in Berlin using the **Open-Meteo API**, with a clean terminal UI powered by `rich`.

---

## Features (Version 1)

- Fetches real-time weather data
- Displays:
  - Temperature
  - Wind speed
- Clean and styled terminal output using `rich`
- Handles API errors and connection issues

---

## API used

[`Open-Meteo API`](https://open-meteo.com)

No API key required 

---

## Requirements

- requests
- rich

```bash
pip install requests rich
```
---

## Usage

```bash
python weather.py
```

---

## Configuration 

The location can be modified in `query_params`

```python
query_params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "current_weather": "true",
    "timezone": "Europe/Berlin"
}
```

---

## Error Handling

- Displays HTTP error codes if the request fails
- Catches and prints connection errors

---

## License

This project is open and free to use.