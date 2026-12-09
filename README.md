# NimbusPay Fraud Detection Assignment

NimbusPay is a digital payments company. Fraud losses increased during the last quarter, and the fraud operations team believes some of the Python code used to score and summarize risk is flawed.

## Quick start

```bash
pip install -r requirements.txt
python src/analyze_fraud.py
pytest
```

## Changes made (risk scoring fixes)

Four rules in `src/risk_rules.py` had the wrong sign, so the riskiest transactions scored *lowest*:

| Rule | Before | After |
|---|---|---|
| Device risk score >= 70 | -25 | +25 |
| International transaction | -15 | +15 |
| Velocity (24h) >= 6 | -20 | +20 |
| Prior chargebacks (>= 2 / 1) | -20 / -5 | +20 / +5 |

Also added `pytest.ini` (`pythonpath = src`) so plain `pytest` works, and tests covering each fixed rule.

### Business impact
- Before: 0 transactions flagged "high"; 8 of 8 chargebacks (about $4,854.98 in losses) were labeled "low" or "medium".
- After: 7 of 8 chargebacks are labeled "high" (100% chargeback rate in that bucket); 1 lands in "medium"; 0 chargebacks are labeled "low".
- Remaining false-positive watch: two VIP GB travel purchases ($2,200 and $2,400) score "medium" on amount alone.
