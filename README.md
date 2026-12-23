fastapi is faster than flask bcz its use asynchronus
components:
1. web server(uvicorn)
    it listens for any changes/requests all time alert

2. sgi(server gateway interface) it act as a translator
between web server and our api code as api code is in
python format and web server handles requests and 
responses in https format, sgi used in fastapi is
starlette(asgi).

3. api code is also asynchronus is fastapi.

they all make fastapi faster as compared to flaskapi.


Flaskapi use synchronus components:
1. Gunicorn 2.werkzug(wsgi) 3.api code is synchronus