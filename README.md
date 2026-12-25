# demo_repo (Sample Target Repository for `repoguard`)

This self-contained git repository ships with pre-seeded branches so you can test and record `repoguard` end-to-end:

- `main`: Clean baseline mini-shop (`payments/service.py`, `orders/checkout.py`, `api/webhooks.py`, `tests/test_checkout.py`).
- `feat/refund-refactor`: Refactors `charge_card(amount_cents, currency, idempotency_key)` in `payments/service.py` while leaving `orders/checkout.py` with the old signature (cross-file bug) and adding a harmless logging helper in `api/webhooks.py` (tests Verifier false-positive suppression).
- `feat/safe-logging`: Clean refactor (negative control for evals).
- `feat/unsafe-export`: Introduces `subprocess.run(..., shell=True)` (security eval case).

## Optional: Push to GitHub for a Live PR Screenshot
```bash
cd demo_repo
git remote add origin https://github.com/<your-user>/repoguard-demo-shop.git
git push -u origin main feat/refund-refactor
# Open a PR on GitHub from feat/refund-refactor -> main, then run:
repoguard review --repo ./demo_repo --base main --head feat/refund-refactor --github-pr <your-user>/repoguard-demo-shop#1
```
