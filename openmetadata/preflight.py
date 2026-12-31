"""Stop before ingestion when it could not store anything.

The ingestion command exits with 0 on a rejected token, which would leave CI green.
"""

import os
import sys
import urllib.error
import urllib.request

SERVICE = "enterprise_lab"


def status(path):
    request = urllib.request.Request(  # noqa: S310
        os.environ["OMD_HOST"].rstrip("/") + path,
        headers={"Authorization": f"Bearer {os.environ['OMD_TOKEN']}"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
            return response.status
    except urllib.error.HTTPError as error:
        return error.code


def main():
    try:
        found = status(f"/v1/services/databaseServices/name/{SERVICE}")
    except OSError as error:
        sys.exit(f"OpenMetadata is unreachable: {error}")
    if found in (401, 403):
        sys.exit("OpenMetadata rejected the token")
    if found == 404 and "doris" not in sys.argv[1:]:
        sys.exit(f"Service {SERVICE} does not exist yet. Run `make metadata` on the lab first.")
    if found not in (200, 404):
        sys.exit(f"OpenMetadata answered {found}")


if __name__ == "__main__":
    main()
