# OpenSOC Toolkit

An early-stage, dependency-free Python toolkit for local defensive security operations and SOC education.

## What works today

Version 0.1.0 provides authentication log triage: count failed logins by source IP, flag sources exceeding a configurable threshold, and report malformed records. It processes normalized JSON Lines locally, without network requests. Example data is synthetic.

## Quick start

Requires Python 3.10 or later. From the repository root:

```sh
python3 -m opensoc examples/auth.jsonl --threshold 5
python3 -m unittest discover -s tests -v
```

Expected: five failed authentications and one alert for 192.0.2.10.

## Input format

One JSON object per line, e.g. `{"event":"authentication_failure","source_ip":"192.0.2.10"}`. Other event types are ignored. Invalid JSON, non-object records and invalid failure IPs are counted as skipped. IPv4 and IPv6 are supported.

## Limitations

Counts cover the entire input file, not a time window. Alerts are triage leads, not proof of compromise; shared IPs and legitimate retries can trigger them. Raw syslog, Elastic and Sigma integrations are not implemented yet. Memory usage grows with unique source IPs. No production readiness or adoption claims are made.

## Roadmap

See [ROADMAP.md](ROADMAP.md). Contributions and reproducible feedback are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
