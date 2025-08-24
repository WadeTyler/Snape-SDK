from snape_mss import SnapeRequest, SnapeResponse

def handler(request: SnapeRequest, response: SnapeResponse) -> SnapeResponse:
    """
    This function serves as a handler for incoming requests and responses.
    This function is meant to be implemented by the user to handle specific logic.
    :param request: the incoming request object
    :param response: the response object to be returned, which can be modified.
    Default response value = {
        status_code=200,
        body="",
        headers={
            "Content-Type": "application/json"
        }
    }
    :return: Response object with the status code, body, and headers
    """

    response.body = {
        "message": "Hello, World!"
    }

    return response