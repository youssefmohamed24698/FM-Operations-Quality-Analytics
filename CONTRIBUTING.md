# Contributing

Thank you for considering a contribution to FM Operations & Quality Analytics.

## Project scope
This project demonstrates reproducible analytics for Facility Management service requests, SLA performance, backlog, quality trends, and root-cause analysis.

## Before you start
- Open an issue to discuss substantial changes or new features.
- Check existing issues and pull requests to avoid duplicate work.
- Keep changes focused and explain the operational problem they solve.

## Data privacy and safety
- Use synthetic or properly anonymized data only.
- Never commit real customer, employee, resident, supplier, site, or company-confidential information.
- Do not upload credentials, API keys, access tokens, or private exports.
- Clearly label simulated data and illustrative results.

## Development workflow
1. Fork the repository and create a focused branch.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run tests with `python -m unittest discover -s tests -v`.
4. Run the analysis with `python src/analyze_fm.py`.
5. If you change KPI logic, update the documentation and add tests for edge cases.
6. Open a pull request describing the change, validation performed, and any limitations.

## Pull request checklist
- [ ] The change has a clear purpose and scope.
- [ ] Tests pass locally.
- [ ] Documentation and data dictionary are updated where needed.
- [ ] No real or confidential data or secrets are included.
- [ ] KPI definitions and denominator rules are explicit.

By participating, you agree to follow the project Code of Conduct.
