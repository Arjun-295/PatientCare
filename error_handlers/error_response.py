from exceptions import AppException
from typing import Optional, Dict, Any
from datetime import datetime, timezone

def create_error_response(
    status_code: int,
    message: str,
    error_code: str,
    details: Optional[Dict[str, Any]] = None,
):
    response = {
        "success": False,
        "error": {
            "status_code": status_code,
            "message": message,
            "error_code": error_code,
            "timestamps": datetime.now(timezone.utc).isoformat()
        }
    }

    if details:
        response["error"]["details"] = details
    
    return response
