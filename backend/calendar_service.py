from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/calendar']

def get_calendar_service():

    flow = InstalledAppFlow.from_client_secrets_file(
        'credentials.json',
        SCOPES
    )

    creds = flow.run_local_server(port=0)

    service = build('calendar', 'v3', credentials=creds)

    return service


def criar_evento():

    service = get_calendar_service()

    evento = {
        "summary": "Aula de Angular",
        "description": "Curso de Angular + FastAPI",
        "start": {
            "dateTime": "2026-04-10T19:00:00",
            "timeZone": "America/Sao_Paulo"
        },
        "end": {
            "dateTime": "2026-04-10T21:00:00",
            "timeZone": "America/Sao_Paulo"
        }
    }

    evento_criado = service.events().insert(
        calendarId="primary",
        body=evento
    ).execute()

    return evento_criado["htmlLink"]