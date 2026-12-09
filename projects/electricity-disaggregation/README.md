# Appliance energy and electricity cost

A one-dimensional convolutional model uses REFIT aggregate household readings to predict appliance demand. The Flask dashboard converts predicted load into energy and monthly cost.

For evenly spaced samples, energy in kWh is the sum of predicted watts times the sample interval in hours, divided by 1,000. The evaluation metric is mean absolute error in watts per appliance. Appliance-level errors, held-out household IDs and prediction traces are needed for a performance plot.

[Literature notes](../../literature.md)
