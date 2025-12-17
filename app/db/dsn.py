from dataclasses import dataclass
from urllib.parse import urlparse, unquote

@dataclass(frozen=True)
class Dsn:
    driver: str   # mysql | postgres
    host: str
    port: int
    user: str
    password: str
    database: str

def parse_dsn(dsn: str) -> Dsn:
    if not dsn:
        raise ValueError("DB_DSN is required (e.g., mysql://user:pass@localhost:3306/db)")
    u = urlparse(dsn)
    scheme = (u.scheme or "").lower()

    if scheme in ("postgres", "postgresql"):
        driver = "postgres"
    elif scheme == "mysql":
        driver = "mysql"
    else:
        raise ValueError(f"Unsupported DB scheme: {scheme}. Use mysql:// or postgres://")

    if not u.hostname:
        raise ValueError("DB_DSN must include host")
    if not u.path or u.path == "/":
        raise ValueError("DB_DSN must include database name, e.g. .../testdb")

    user = unquote(u.username or "")
    password = unquote(u.password or "")
    if not user:
        raise ValueError("DB_DSN must include username")

    port = u.port or (5432 if driver == "postgres" else 3306)
    database = u.path.lstrip("/")

    return Dsn(driver=driver, host=u.hostname, port=int(port), user=user, password=password, database=database)
