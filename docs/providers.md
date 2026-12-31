# Providers

25 providers with recorded incidents. Percentiles are suppressed below n=10 and medians below n=5, so thin samples show an em dash rather than a number the data cannot support. Azure is tracked but absent here: it publishes only active incidents, so it contributes no historical records.

| Provider | Category | Incidents | Median MTTR | p90 MTTR | Longest |
| --- | --- | ---: | ---: | ---: | ---: |
| Twilio | comms | 11521 | 4.6h | 19.3h | 1174.9h |
| Cloudflare | cdn | 6998 | 4.0h | 8.5h | 5350.4h |
| Grafana Cloud | observability | 832 | 1.6h | 18.9h | 2571.2h |
| GitHub | devtools | 702 | 1.1h | 4.5h | 62.0h |
| DigitalOcean | cloud | 515 | 2.4h | 9.6h | 304.2h |
| Supabase | paas | 486 | 2.5h | 20.6h | 2129.0h |
| Vercel | paas | 405 | 1.2h | 5.9h | 339.2h |
| Sentry | observability | 360 | 1.4h | 5.8h | 668.4h |
| CircleCI | devtools | 331 | 1.1h | 8.0h | 96.0h |
| MongoDB Atlas | data | 285 | 2.0h | 23.1h | 4467.0h |
| Confluent Cloud | data | 271 | 3.2h | 26.3h | 2821.4h |
| Elastic Cloud | observability | 267 | 3.2h | 28.4h | 708.5h |
| Zoom | comms | 243 | 1.7h | 23.7h | 1944.0h |
| Netlify | paas | 238 | 41m | 3.9h | 347.3h |
| Discord | comms | 228 | 56m | 4.9h | 664.8h |
| Snowflake | data | 219 | 2.0h | 10.0h | 1844.0h |
| OpenAI | ai | 176 | 1.9h | 14.5h | 93.5h |
| Datadog | observability | 137 | 1.2h | 4.1h | 49.9h |
| New Relic | observability | 112 | 1.0h | 5.1h | 52.3h |
| Amazon Web Services | cloud | 97 | — | — | — |
| npm | devtools | 70 | 1.8h | 5.9h | 20.9h |
| HashiCorp Cloud | devtools | 61 | 3.3h | 91.3h | 345.8h |
| Atlassian | devtools | 39 | 2.0h | 37.4h | 261.0h |
| Google Cloud Platform | cloud | 8 | 8.4h | — | 516.0h |
| Microsoft Azure | cloud | 1 | — | — | — |

## By category

| Category | Providers | Incidents | Major or worse |
| --- | ---: | ---: | ---: |
| ai | 1 | 176 | 22 |
| cdn | 1 | 6998 | 148 |
| cloud | 4 | 621 | 37 |
| comms | 3 | 11992 | 123 |
| data | 3 | 775 | 284 |
| devtools | 5 | 1203 | 261 |
| observability | 5 | 1708 | 610 |
| paas | 3 | 1129 | 259 |
