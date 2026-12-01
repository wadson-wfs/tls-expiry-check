#!/usr/bin/env python3
"""Check the expiration date of a TLS certificate using the system trust store."""
import argparse
import datetime as dt
import socket
import ssl
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('hostname', help='DNS hostname (without https://)')
    parser.add_argument('--port', type=int, default=443)
    parser.add_argument('--warn-days', type=int, default=30)
    parser.add_argument('--timeout', type=float, default=5)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535 or args.warn_days < 0 or args.timeout <= 0:
        parser.error('port must be 1–65535, warn-days nonnegative and timeout positive')
    try:
        context = ssl.create_default_context()
        with socket.create_connection((args.hostname, args.port), timeout=args.timeout) as sock:
            with context.wrap_socket(sock, server_hostname=args.hostname) as tls:
                cert = tls.getpeercert()
        expires = dt.datetime.fromtimestamp(ssl.cert_time_to_seconds(cert['notAfter']), tz=dt.timezone.utc)
        remaining = expires - dt.datetime.now(dt.timezone.utc)
        print(f'{args.hostname}:{args.port} expires {expires.isoformat()} ({remaining.days} days remaining)')
        if remaining <= dt.timedelta(days=args.warn_days):
            print(f'WARNING: expires within {args.warn_days} days', file=sys.stderr)
            return 1
        return 0
    except (OSError, ssl.SSLError, ValueError, KeyError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
