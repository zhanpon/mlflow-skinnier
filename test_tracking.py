import unittest

import mlflow


class TestTracking(unittest.TestCase):
    def test_tracking(self):
        mlflow.set_tracking_uri("http://localhost:5000")
        mlflow.set_experiment("MLflow Skinnier")

        with mlflow.start_run():
            mlflow.log_params({"magical_param": 3.1415})
            mlflow.log_metric("cool_metric", 0.8)


if __name__ == "__main__":
    unittest.main()
