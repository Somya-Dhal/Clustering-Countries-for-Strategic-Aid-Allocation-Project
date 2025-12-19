from flask import Flask, request, jsonify
import joblib
import numpy as np

def create_app():
    app = Flask(__name__)

    # 🔹 Load models ONCE at startup
    kmeans_model = joblib.load("models/Kmeansmodel_for_clustering.joblib")
    dbscan_model = joblib.load("models/DBSCANmodel_for_clustering.joblib")

    @app.route('/cluster_kmeans', methods=['POST'])
    def cluster_kmeans():
        data = request.get_json()
        X = np.array(data["X"])

        labels = kmeans_model.predict(X)
        return jsonify({"clusters": labels.tolist()})

    @app.route('/cluster_dbscan', methods=['POST'])
    def cluster_dbscan():
        data = request.get_json()
        X = np.array(data["X"])

        # DBSCAN has no predict()
        labels = dbscan_model.fit_predict(X)
        return jsonify({"clusters": labels.tolist()})

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
