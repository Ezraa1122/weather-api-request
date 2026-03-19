import requests
from rich.console import Console
from rich.panel import Panel

console = Console()

base_url = "https://api.open-meteo.com/v1/forecast"

query_params = {
    "latitude" : 52.52,
    "longitude" : 13.41,
    "current_weather" : "true",
    "timezone" : "Europe/Berlin"
}

try:
    response = requests.get(base_url, query_params)

    if response.status_code == 200:
        data = response.json()

        temp = data["current_weather"]["temperature"]
        wind = data["current_weather"]["windspeed"]

        console.print(Panel(
            f"[bold cyan]Berlin Weather[/bold cyan]\n"
            f"Temperature: [yellow]{temp}°C[/yellow]\n"
            f"Wind Speed: [blue]{wind} km/h[/blue]",
            title="API response"
        ))
    else:
        console.print(f"[red]Error {response.status_code}[/red]")
except Exception as e:
    console.print(f"[bold red]Connection Failed:[/bold red] {e}")