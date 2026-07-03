# Access log summary report

An Apache-style access log is available at `/app/access.log`. Each non-empty line
is one HTTP request and begins with the client IP address, followed by an Apache
"common log format" record that includes the quoted request line
(e.g. `"GET /index.html HTTP/1.1"`).

Analyze the log and write a summary to `/app/report.json`. The file must contain a
single JSON object with exactly these three keys:

- `total_requests` (integer): the number of request lines in the log — i.e. the
  count of non-empty lines.
- `unique_ips` (integer): the number of distinct client IP addresses, where the
  client IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path (the second token inside the quoted
  request line, e.g. `/index.html`) that appears in the most request lines. If two
  or more paths are tied for the most requests, choose the lexicographically
  smallest path. In this log there is a single unambiguous most-requested path.

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most-requested path (with ties broken as described above).
