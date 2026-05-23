from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from fastapi import Request

def get_client_ip(request: Request) -> str:
    # Handle proxies like Cloud Run
    forwarded_for = request.headers.get("X-Forwarded-For")
    if forwarded_for:
        return forwarded_for.split(",")[0]
    return get_remote_address(request)

# Include user_id if authenticated
def get_user_or_ip(request: Request) -> str:
    user = getattr(request.state, "user", None)
    if user and isinstance(user, dict) and "uid" in user:
        return user["uid"]
    return get_client_ip(request)

limiter = Limiter(key_func=get_user_or_ip)
