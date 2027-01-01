# How to interpret the results

Use [the training code](../../backend/src/gadded/energy/load_ml.py) and [load tests](../../backend/tests/unit/test_load_ml.py) to reproduce metrics. Record the seed, split, feature schema, model version and source profile set with any reported score.

- Silhouette measures separation of the training clusters. Adjusted Rand index compares held-out assignments with synthetic category labels.
- Compare held-out classifier accuracy with the deterministic lookup baseline. Macro precision, recall and F1 give each class equal weight. These metrics describe synthetic data.
- Separately check monthly reconciliation, low-confidence fallback and hourly balance. A correct monthly total alone says little about the shape.
- For [regulations](../../backend/tests/unit/test_regulatory.py), [vendors](../../backend/tests/unit/test_vendors.py) and [explanations](../../backend/tests/unit/test_cloud_features.py), inspect citations, unsupported fields and failure paths. A mock response cannot prove provider availability.

[Context index](../README.md)
