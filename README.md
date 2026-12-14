# Saerha | سعّرها

Arabic and English, browser-only pricing tools for freelancers and small businesses: eight calculators, printable invoices and quotes, and sample guidance. No account, external API, analytics, or exchange rate conversion. Estimates and printable drafts are not proof of payment or certified tax invoices.

أدوات مجانية بالعربي والإنجليزي لتسعير العمل الحر وحساب التكاليف وإعداد فواتير وعروض أسعار للطباعة. الحساب محلي في المتصفح، والعملات للتسمية والدقة وليست لتحويل سعر الصرف.

## Run locally

Requires Python 3.9+ and Node.js 18+ to run the test suites. No dependencies to install.

```sh
python3 build.py
node --test tests.cjs
python3 test_pages.py
node test_edge_cases.cjs
python3 test_distribution.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8080/ (Arabic) or http://127.0.0.1:8080/en/ (English). The site uses root-relative links; serve it at the root of a host. Set `SAERHA_ORIGIN` to your public HTTP(S) origin before building and testing if you later deploy to another host.

Example: enter a target net of 90 USD and commission of 10% to get a quote of 100 USD. For invoices, use your browser’s print dialog to save to PDF.

## Contributing

Run all four test commands above before proposing changes. Use synthetic values in tests and bug reports; never attach real invoices, customer data or credentials. Start with a small reproducible example and state the expected and actual output.

## License

MIT. See [LICENSE](LICENSE). This repository excludes the commercial workbook and launch materials.
