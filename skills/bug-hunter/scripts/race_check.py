#!/usr/bin/env python3
"""Send several identical requests at once to look for concurrency bugs.

Only for your own application, locally or on staging. Example:

  export AUTH="Bearer test-account-token"
  python3 race_check.py http://localhost:3000/api/coupon/redeem \\
      --data '{"code":"TEST10"}' --header-env Authorization=AUTH -n 10

Non-local hosts must be repeated with --allow-host to show it is intentional.
Afterwards, check the database: response codes alone do not prove the data is right.
"""
import argparse
import http.client
import os
import sys
import threading
from collections import Counter
from urllib.parse import urlsplit

MAX_REQUESTS = 50


def is_local(host):
    return host in {"localhost", "127.0.0.1", "::1"} or host.endswith((".localhost", ".test"))


def build_headers(args, parser):
    headers = {}
    for item in args.header:
        name, sep, value = item.partition(":")
        if not sep:
            parser.error(f"header format must be 'Name: value': {item}")
        headers[name.strip()] = value.strip()
    for item in args.header_env:
        name, sep, var = item.partition("=")
        if not sep or var not in os.environ:
            parser.error(f"format must be Name=VARIABLE and the variable must exist: {item}")
        headers[name] = os.environ[var]
    if args.data is not None and not any(k.lower() == "content-type" for k in headers):
        headers["Content-Type"] = "application/json"
    return headers


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url")
    p.add_argument("-X", "--method", default="POST")
    p.add_argument("-n", type=int, default=10, help=f"number of requests, 2 to {MAX_REQUESTS}")
    p.add_argument("--data", help="request body")
    p.add_argument("--header", action="append", default=[], help="'Name: value'")
    p.add_argument("--header-env", action="append", default=[], help="Name=VARIABLE, so the token does not show in shell history")
    p.add_argument("--allow-host", help="host name of your own staging server")
    p.add_argument("--timeout", type=float, default=15)
    args = p.parse_args()

    url = urlsplit(args.url)
    if url.scheme not in ("http", "https") or not url.hostname:
        p.error("URL must be complete, starting with http:// or https://")
    if not 2 <= args.n <= MAX_REQUESTS:
        p.error(f"-n must be 2 to {MAX_REQUESTS}")
    if not is_local(url.hostname) and args.allow_host != url.hostname:
        p.error(f"{url.hostname} is not a local host. If this is your own staging server, add --allow-host {url.hostname}")

    headers = build_headers(args, p)
    body = args.data.encode() if args.data is not None else None
    path = (url.path or "/") + (f"?{url.query}" if url.query else "")
    conn_type = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
    barrier = threading.Barrier(args.n)
    results = [None] * args.n

    def worker(i):
        conn = conn_type(url.hostname, url.port, timeout=args.timeout)
        connect_error = None
        try:
            conn.connect()
        except OSError as e:
            connect_error = e
        barrier.wait()  # every connection is ready first, then all are released together
        try:
            if connect_error:
                raise connect_error
            conn.request(args.method.upper(), path, body=body, headers=headers)
            res = conn.getresponse()  # redirects are deliberately not followed
            results[i] = (str(res.status), res.read(300).decode("utf-8", "replace"))
        except (OSError, http.client.HTTPException) as e:
            results[i] = ("FAILED", f"{type(e).__name__}: {e}")
        finally:
            conn.close()

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(args.n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print("Summary:", dict(Counter(status for status, _ in results)))
    for (status, text), count in Counter(results).most_common():
        print(f"  {count}x {status}  {text!r}")
    print(f"\n{sum(s.startswith('2') for s, _ in results)} of {args.n} returned 2xx. "
          "If this operation should succeed only once, check the data.")
    return 1 if all(s == "FAILED" for s, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
