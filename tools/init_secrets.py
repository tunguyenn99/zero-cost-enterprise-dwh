"""Create one complete credential set. Existing credentials are never regenerated."""

import base64
import os
import re
import secrets
import stat
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

NAMES = """pg_root pg_writer pg_cdc mysql_root mysql_writer mysql_reader
doris_root doris_admin doris_load doris_dbt doris_bi doris_batch
minio_root minio_writer airflow_fernet airflow_web superset_key superset_admin""".split()


def validate(root: Path):
    info = root.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("Secret directory must be private, owned by this user and not a symlink")
    values = set()
    for name in NAMES:
        file = root / name
        if not file.is_file() or file.is_symlink():
            raise ValueError(
                f"Missing or unsafe secret: {name}. Restore the original credential set."
            )
        info = file.lstat()
        if info.st_uid != os.getuid() or info.st_nlink != 1 or info.st_mode & 0o022:
            raise ValueError(f"Unsafe secret permissions: {name}")
        pattern = r"[A-Za-z0-9_-]{43}=" if name == "airflow_fernet" else r"[a-f0-9]{48}"
        value = file.read_text()
        if not re.fullmatch(pattern, value) or value in values:
            raise ValueError(f"Invalid or reused credential: {name}")
        values.add(value)


def initialize(root: Path):
    if root.parent.is_symlink():
        raise ValueError("Refusing a symlinked state directory")
    if root.exists() or root.is_symlink():
        validate(root)
        return

    root.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Publish only a complete set. Container UIDs differ, so retain a private
    # host directory and bind-mount the individual read-only files.
    with TemporaryDirectory(dir=root.parent) as tmp:
        staging = Path(tmp)
        for name in NAMES:
            value = (
                base64.urlsafe_b64encode(secrets.token_bytes(32)).decode()
                if name == "airflow_fernet"
                else secrets.token_hex(24)
            )
            with (staging / name).open("x") as f:
                f.write(value)
                os.fchmod(f.fileno(), 0o444)
        validate(staging)
        staging.rename(root)


def main():
    root = Path(".local/secrets")
    if not root.exists():
        volumes = subprocess.check_output(
            ["docker", "volume", "ls", "--format", "{{.Name}}"], text=True
        )
        if any(name.startswith("enterprise-lab_") for name in volumes.splitlines()):
            raise SystemExit(
                "Existing lab volumes found. Restore .local/secrets before continuing."
            )
    initialize(root)


if __name__ == "__main__":
    main()
