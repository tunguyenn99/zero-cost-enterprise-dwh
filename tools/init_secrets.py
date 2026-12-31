"""Create the lab credentials. Existing credentials are never regenerated."""

import base64
import os
import re
import secrets
import stat
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

CORE = """pg_root pg_writer pg_cdc mysql_root mysql_writer mysql_reader
doris_root doris_admin doris_load doris_dbt doris_bi doris_batch
minio_root minio_writer airflow_fernet airflow_web superset_key superset_admin""".split()
# Added after the first release. A lab without them receives them once. The value is the
# data volume that already holds the credential, or None when it can be applied again.
ADDED = {
    "pg_monitor": None,
    "doris_monitor": None,
    "doris_catalog": None,
    "grafana_admin": "grafana_data",
    "omd_db": "omd_db",
    "omd_admin": "omd_db",
    "omd_fernet": "omd_db",
    "omd_jwt_private": "omd_db",
    "omd_jwt_public": "omd_db",
}
NAMES = [*CORE, *ADDED]
KEY_PAIR = ("omd_jwt_private", "omd_jwt_public")
HEX = r"[a-f0-9]{48}"
FERNET = r"[A-Za-z0-9_-]{43}="
PATTERNS = {"airflow_fernet": FERNET, "omd_fernet": FERNET, "omd_admin": "Lab1!" + HEX}


def generate(name: str) -> bytes:
    if PATTERNS.get(name) == FERNET:
        return base64.urlsafe_b64encode(secrets.token_bytes(32))
    # OpenMetadata requires upper case, lower case, a digit and a symbol.
    prefix = "Lab1!" if name == "omd_admin" else ""
    return (prefix + secrets.token_hex(24)).encode()


def generate_key_pair() -> dict[str, bytes]:
    def openssl(*args, data=None):
        return subprocess.run(
            ["openssl", *args], input=data, capture_output=True, check=True
        ).stdout

    pem = openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048")
    private = openssl("pkcs8", "-topk8", "-nocrypt", "-outform", "DER", data=pem)
    return dict(
        zip(
            KEY_PAIR,
            (private, openssl("pkey", "-pubout", "-outform", "DER", data=pem)),
            strict=True,
        )
    )


def write(directory: Path, name: str, value: bytes):
    with (directory / name).open("xb") as f:
        f.write(value)
        os.fchmod(f.fileno(), 0o444)


def validate(root: Path, names=NAMES):
    info = root.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("Secret directory must be private, owned by this user and not a symlink")
    values = set()
    for name in names:
        file = root / name
        if not file.is_file() or file.is_symlink():
            raise ValueError(
                f"Missing or unsafe secret: {name}. Restore the original credential set."
            )
        info = file.lstat()
        if info.st_uid != os.getuid() or info.st_nlink != 1 or info.st_mode & 0o022:
            raise ValueError(f"Unsafe secret permissions: {name}")
        value = file.read_bytes()
        if name in KEY_PAIR:
            valid = value.startswith(b"\x30\x82")
        else:
            valid = re.fullmatch(PATTERNS.get(name, HEX).encode(), value)
        if not valid or value in values:
            raise ValueError(f"Invalid or reused credential: {name}")
        values.add(value)


def create(directory: Path, names):
    for name in names:
        if name not in KEY_PAIR:
            write(directory, name, generate(name))
    if set(KEY_PAIR) <= set(names):
        for name, value in generate_key_pair().items():
            write(directory, name, value)


def initialize(root: Path, volumes=()):
    if root.parent.is_symlink():
        raise ValueError("Refusing a symlinked state directory")
    if root.exists() or root.is_symlink():
        validate(root, CORE)
        missing = [n for n in ADDED if not (root / n).exists() and not (root / n).is_symlink()]
        for name in missing:
            if ADDED[name] in volumes:
                raise ValueError(f"Missing secret: {name}. Restore the original credential set.")
        if len(set(KEY_PAIR) & set(missing)) == 1:
            raise ValueError("Incomplete OpenMetadata key pair. Restore the original files.")
        create(root, missing)
        validate(root)
        return

    root.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Publish only a complete set. Container UIDs differ, so retain a private
    # host directory and bind-mount the individual read-only files.
    with TemporaryDirectory(dir=root.parent) as tmp:
        staging = Path(tmp)
        create(staging, NAMES)
        validate(staging)
        staging.rename(root)


def main():
    root = Path(".local/secrets")
    listing = subprocess.check_output(
        ["docker", "volume", "ls", "--format", "{{.Name}}"], text=True
    )
    prefix = "enterprise-lab_"
    volumes = {v.removeprefix(prefix) for v in listing.splitlines() if v.startswith(prefix)}
    if not root.exists() and volumes:
        raise SystemExit("Existing lab volumes found. Restore .local/secrets before continuing.")
    initialize(root, volumes)


if __name__ == "__main__":
    main()
