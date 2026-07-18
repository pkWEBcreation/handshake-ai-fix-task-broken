An Apache-style access log is located at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must satisfy these success criteria:

1. The file `/app/report.json` exists.
2. The file `/app/report.json` contains valid JSON.
3. The JSON contains a key `total_requests` whose value is the integer `6`.
4. The JSON contains a key `unique_ips` whose value is the integer `3`.
5. The JSON contains a key `top_path` whose value is the string `"/index.html"`.
