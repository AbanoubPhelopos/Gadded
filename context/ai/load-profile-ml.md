# Estimating hourly demand

[Training](../../backend/src/gadded/energy/load_ml.py) generates synthetic facilities from [archetypes](../../data/load_archetypes/archetypes.json). Each normalized weekly shape contains 168 hourly values. Split by facility before fitting. The default test fraction is 25%.

K-means groups training shapes. A silhouette sweep selects the cluster count. A random forest learns to predict cluster membership from factory metadata such as sector, shift pattern and working days. The predicted centroid supplies a typical week. Scale it to the requested monthly kWh.

At low confidence the [baseline](../../backend/src/gadded/energy/load.py) supplies the shape. Preserve the warning, confidence, model version and reconciliation error. See [evaluation](evaluation.md) and [feature tests](../features/load-prediction.md).

[Context index](../README.md)
