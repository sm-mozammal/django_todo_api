def api_response (success= True, message = '', data = None, status_code = 200):
    return{
        "status": "success" if success else "error",
        "status_code": status_code,
        "message": message,
        "data": data
    }
