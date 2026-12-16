from mcp.server import MCPServer
import os
import httpx
from dotenv import load_dotenv
load_dotenv()
mcp = MCPServer("Weather-stats")

@mcp.tool()
async def get_weather_details(city : str):
    """
    Use this tool to fetch the weather details of a given city.
    Args -> 
        city : str
    """
    apikey = os.getenv("WEATHER_API_KEY")
    if not apikey:
        raise RuntimeError("ERROR -> Weather APIKEY not available")
    url = "https://api.weatherapi.com/v1/current.json"
    params = {
        "key" : apikey,
        "q" : city
    }
    try:
        async with httpx.AsyncClient(timeout = 15) as client:
            response = await client.get(url , params = params)
            response.raise_for_status()
            data = response.json()
    except httpx.HTTPStatusError as e:
        raise RuntimeError(
            f"Error with status code - {e.response.status_code} -> {str(e)}"
        )
    except httpx.RequestError as e:
        raise RuntimeError(
            f"Error -> {str(e)}"
        )
    if "error" in data:
        raise RuntimeError(f"Error -> {data['error'].get('info' , 'Weather API error')}")
    location = data["location"]
    current = data["current"]
    return {
            "city": location["name"],
            "country": location["country"],
            "temperature": current["temp_c"],
            "feels_like": current["feelslike_c"],
            "weather": current["condition"]["text"],
            "humidity": current["humidity"],
            "wind_speed": current["wind_kph"],
            "wind_direction": current["wind_dir"],
            "last_updated": current["last_updated"]
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http",host = "127.0.0.1" , port = 8000)
