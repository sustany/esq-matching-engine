# What happens if the chosen lawyer becomes unavailable?

**Local review · December 26, 2026** · [Source before this change](https://github.com/sustany/esq-matching-engine/tree/4552b34ea5e7cc157c5c19816cd3ff2682b4b3d7)

The selection example passed. The checked connector uses the expected HTTPS host.

## Run it yourself

From a clean Git checkout use Python 3.12. The short example needs no account or installation of packages.

```sh
python3 review/example.py
python3 review/check.py
```

B’s fee stays unknown. The selection pauses when B becomes unavailable. Changing the recipient or message requires a new review.

This is a model of the [selection exercise](../REVIEW-EXAMPLE.md). It makes no claims about production ranking, inbox access or delivery. See the [separate ordering test](https://github.com/sustany/esq-verification) for one component.

## What the checks cover

[The checker](check.py) inspects tracked text for selected credential markers, checks the required review files and tests three synthetic rejection cases. It also reads the connector configuration locally and checks the HTTPS host and path. These checks cannot rule out every security issue. Package results apply only to the dependency lists audited on the review date.

The [workflow](../.github/workflows/evidence.yml) includes checking the tracked text and running the example. This repository has no application build in this check. Look up the exact revision in [GitHub Actions](https://github.com/sustany/esq-matching-engine/actions) to distinguish a hosted result from this local review.
