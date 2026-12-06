# NDPA 2023 and GAID 2025 Compliance Audit Return Checklist

Open-source JSON datasets, printable Markdown checklist, and zero-dependency Python CLI for Nigeria's **Nigeria Data Protection Act (NDPA) 2023** and the **NDPC General Application and Implementation Directive (GAID) 2025**.

Built and maintained by **[Estreat Solutions Limited](https://estreat.ng/)** (Lagos, Nigeria) to help Nigerian DPOs, compliance teams, engineers, and licensed Data Protection Compliance Organisations (DPCOs) structure compliance records ahead of the **31 March** annual Compliance Audit Return (CAR) deadline.

## What Is Included

| File | Purpose |
| --- | --- |
| [`CHECKLIST.md`](./CHECKLIST.md) | Printable 10-part Schedule 2 CAR preparation checklist with checkboxes |
| [`data/gaid-2025-schedule2-checklist.json`](./data/gaid-2025-schedule2-checklist.json) | Machine-readable GAID 2025 Schedule 2 domains, controls, and statutory citations |
| [`data/ndpa-2023-reference.json`](./data/ndpa-2023-reference.json) | NDPA 2023 Section 25 lawful bases, Part IV data subject rights, and GAID Article 10 deadlines |
| [`ndpa_checklist.py`](./ndpa_checklist.py) | Zero-dependency Python 3.10+ CLI for 72-hour breach deadlines (WAT) and CAR filing dates |

## Quick Start (Zero Dependencies)

```bash
# Calculate the exact 72-hour NDPA Section 40 breach deadline in Africa/Lagos (WAT, UTC+1)
python3 ndpa_checklist.py breach 2026-12-06 09:30

# Check CAR filing rule under GAID 2025 Article 10(7) vs Article 10(8)
python3 ndpa_checklist.py car-deadline --incorporated 2021-04-15 --tier EHL

# Print full checklist summary or filter a single domain (governance, ropa, processors, breach, dpco)
python3 ndpa_checklist.py list --domain breach
```

## Free Online Tools and Guides

- [5-Question NDPA Readiness Check](https://estreat.ng/readiness/)
- [72-Hour NDPA Breach Notification Calculator (WAT)](https://estreat.ng/tools/breach-clock/)
- [2027 NDPC Compliance Audit Return Checklist](https://estreat.ng/guides/ndpc-car-checklist-2027/)
- [NDPA Compliance Software Buyer's Guide (Nigeria)](https://estreat.ng/guides/ndpa-compliance-software-nigeria/)
- [Estreat for Licensed DPCOs](https://estreat.ng/dpco/)
- [Estreat NDPA MCP Server](https://github.com/NijTeck/estreat-ndpa-mcp) (connect NDPA/GAID references directly to Claude, Cursor, VS Code, or ChatGPT)

## Official Estreat Channels

- Website: [estreat.ng](https://estreat.ng/)
- YouTube: [youtube.com/@EstreatNG](https://www.youtube.com/@EstreatNG)
- LinkedIn: [linkedin.com/company/estreat](https://www.linkedin.com/company/estreat/)
- X: [x.com/estreatng](https://x.com/estreatng)
- Substack: [estreatng.substack.com](https://estreatng.substack.com/)
- DEV Community: [dev.to/estreat](https://dev.to/estreat)
- Hugging Face Dataset: [estreatng/nigeria-ndpa-2023-gaid-2025](https://huggingface.co/datasets/estreatng/nigeria-ndpa-2023-gaid-2025)
- Crunchbase: [crunchbase.com/organization/estreat](https://www.crunchbase.com/organization/estreat)
- Crozdesk: [crozdesk.com/software/estreat](https://crozdesk.com/software/estreat)
- SaaSHub: [saashub.com/estreat](https://www.saashub.com/estreat)
- PyPI: [pypi.org/project/ndpa-gaid-2025-checklist](https://pypi.org/project/ndpa-gaid-2025-checklist/)

## Regulatory Boundary

Estreat Solutions Limited builds data protection compliance software in Lagos, Nigeria. Estreat is **not** a licensed Data Protection Compliance Organisation (DPCO) and **not** a law firm. Organisations required to file an annual Compliance Audit Return must have their audit conducted and filed through a DPCO licensed by the Nigeria Data Protection Commission (NDPC).

## License

MIT License. Copyright (c) 2026 Estreat Solutions Limited.
