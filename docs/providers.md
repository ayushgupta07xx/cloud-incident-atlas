# Providers

25 providers with recorded incidents. Percentiles are suppressed below n=10 and medians below n=5, so thin samples show an em dash rather than a number the data cannot support. Azure is tracked but absent here: it publishes only active incidents, so it contributes no historical records.

| Provider | Category | Incidents | Median MTTR | p90 MTTR | Longest |
| --- | --- | ---: | ---: | ---: | ---: |
| Twilio | comms | 11477 | 4.6h | 19.2h | 1174.9h |
| Cloudflare | cdn | 6974 | 4.0h | 8.5h | 5350.4h |
| Grafana Cloud | observability | 825 | 1.5h | 18.8h | 2571.2h |
| GitHub | devtools | 696 | 1.1h | 4.6h | 62.0h |
| DigitalOcean | cloud | 515 | 2.4h | 9.6h | 304.2h |
| Supabase | paas | 474 | 2.5h | 21.0h | 2129.0h |
| Vercel | paas | 401 | 1.2h | 6.0h | 339.2h |
| Sentry | observability | 358 | 1.4h | 5.9h | 668.4h |
| CircleCI | devtools | 331 | 1.1h | 8.0h | 96.0h |
| MongoDB Atlas | data | 283 | 2.0h | 23.2h | 4467.0h |
| Confluent Cloud | data | 269 | 3.2h | 26.4h | 2821.4h |
| Elastic Cloud | observability | 266 | 3.2h | 24.4h | 708.5h |
| Netlify | paas | 238 | 41m | 3.9h | 347.3h |
| Zoom | comms | 236 | 1.7h | 23.7h | 1944.0h |
| Discord | comms | 228 | 56m | 4.9h | 664.8h |
| Snowflake | data | 219 | 2.0h | 10.0h | 1844.0h |
| OpenAI | ai | 170 | 1.8h | 14.5h | 93.5h |
| Datadog | observability | 128 | 1.2h | 3.7h | 49.9h |
| New Relic | observability | 112 | 1.0h | 5.1h | 52.3h |
| Amazon Web Services | cloud | 97 | — | — | — |
| npm | devtools | 70 | 1.8h | 5.9h | 20.9h |
| HashiCorp Cloud | devtools | 56 | 3.0h | 82.0h | 283.9h |
| Atlassian | devtools | 39 | 2.0h | 37.4h | 261.0h |
| Google Cloud Platform | cloud | 8 | 8.4h | — | 516.0h |
| Microsoft Azure | cloud | 1 | — | — | — |

## By category

| Category | Providers | Incidents | Major or worse |
| --- | ---: | ---: | ---: |
| ai | 1 | 170 | 21 |
| cdn | 1 | 6974 | 148 |
| cloud | 4 | 621 | 37 |
| comms | 3 | 11941 | 123 |
| data | 3 | 771 | 282 |
| devtools | 5 | 1192 | 260 |
| observability | 5 | 1689 | 608 |
| paas | 3 | 1113 | 255 |
