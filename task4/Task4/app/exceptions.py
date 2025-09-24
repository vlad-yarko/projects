class CustomException(Exception):
    def __init__(self, message):
        self.message = message


def error_404(request: Request, exception):
    return JSONResponse(
        status_code=404,
        content={
            'message': "Stupid"
        }
    )


app.add_exception_handler(404, error_404)


@app.get("/custom_exception")
async def custom_exception_hand():
    raise CustomException(message="This is my custom exception")


def handle_custom_exception(request: Request, exception: CustomException):
    return JSONResponse(
        status_code=400,
        content={
            'message': str(exception.message)
        }
    )


app.add_exception_handler(CustomException, handle_custom_exception)