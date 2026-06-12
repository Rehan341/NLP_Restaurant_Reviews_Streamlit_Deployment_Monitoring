y_pred = sentiment_pipeline.predict(X_test)
y_prob = sentiment_pipeline.predict_proba(X_test).max(axis=1)

metrics = {
    "Accuracy": accuracy_score(y_test, y_pred),
    "Precision": precision_score(y_test, y_pred),
    "Recall": recall_score(y_test, y_pred),
    "F1 Score": f1_score(y_test, y_pred),
    "Average Confidence": float(y_prob.mean())
}

pd.DataFrame([metrics]).round(4)
