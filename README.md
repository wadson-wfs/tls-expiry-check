# TLS expiry check

A small Python command-line tool for checking when a server’s TLS certificate expires. It uses Python’s standard library and the system trust store, with no third-party dependencies.

## Usage

Requires Python 3. Run from the repository directory:

```sh
python3 tls_check.py example.com
python3 tls_check.py example.com --port 443 --warn-days 30 --timeout 5
```

Pass a hostname without `https://`. The tool prints the expiration time in UTC and the number of whole days remaining.

## Exit codes

- `0`: certificate is valid and expires after the warning threshold.
- `1`: certificate expires within the warning threshold (30 days by default).
- `2`: invalid arguments, connection failure, or certificate validation error.

The connection validates the certificate chain and hostname against the system trust store. An expired, untrusted, or mismatched certificate is reported as an error. This tool checks one endpoint at a time; it is not a replacement for continuous monitoring.

## Project status

This is a new project intended to make a basic certificate expiry check easy to run in local workflows or scripts. Issues and contributions are welcome.

## License

MIT.
