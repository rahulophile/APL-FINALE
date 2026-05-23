import httpx
from app.config import settings

class WeatherService:
    async def get_current_weather(self, lat: float, lon: float) -> dict:
        if settings.openweather_api_key == "dummy_key":
            return {"main": {"temp": 25}, "weather": [{"main": "Clear", "description": "clear sky"}]}
            
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={"lat": lat, "lon": lon, "appid": settings.openweather_api_key, "units": "metric"}
            )
            if resp.status_code == 200:
                return resp.json()
            return {"error": "Weather fetch failed"}

weather_service = WeatherService()
