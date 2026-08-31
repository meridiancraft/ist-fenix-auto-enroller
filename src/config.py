from datetime import date

BASE_URL = "https://fenix.tecnico.ulisboa.pt/api/fenix/v1"
FENIX_BASE_URL = "https://fenix.tecnico.ulisboa.pt"

DEFAULT_LANG = "pt-PT"
DEFAULT_SESSION_TIMEOUT = 10


def get_current_academic_term() -> str:
    today = date.today()
    start_year = today.year if today.month >= 8 else today.year - 1
    return f"{start_year}/{start_year + 1}"


def get_available_academic_terms(years_back: int = 2, years_forward: int = 1) -> list:
    current_start = int(get_current_academic_term().split("/")[0])
    return [f"{year}/{year + 1}" for year in range(current_start - years_back, current_start + years_forward + 1)]


DEFAULT_ACADEMIC_TERM = get_current_academic_term()

BROWSER_TIMEOUT = 20
PAGE_LOAD_TIMEOUT = 30

SHIFT_TYPES = ["T", "TP", "L", "PB"]

DEGREE_TYPE_ORDER = {
    "Licenciatura": 1,
    "Mestrado": 2,
    "Minor": 3,
    "Diploma de Estudos Avançados": 4,
    "HACS": 5,
}
