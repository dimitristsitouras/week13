import logging
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

logger = logging.getLogger(__name__)

def split_data(df: pd.DataFrame):
    X = df.drop(columns=["label"])
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    return X_train, X_test, y_train, y_test

def train_model(X_train: pd.DataFrame, y_train: pd.Series) -> RandomForestClassifier:
    rf_model = RandomForestClassifier(
        n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1
    )
    rf_model.fit(X_train, y_train)
    return rf_model

def evaluate_model(rf_model: RandomForestClassifier, X_test: pd.DataFrame, y_test: pd.Series):
    y_prob = rf_model.predict_proba(X_test)[:, 1]
    y_pred = (y_prob >= 0.25).astype(int)

    logger.info("Accuracy:  %.4f", accuracy_score(y_test, y_pred))
    logger.info("Precision: %.4f", precision_score(y_test, y_pred))
    logger.info("Recall:    %.4f", recall_score(y_test, y_pred))
    logger.info("F1-Score:  %.4f", f1_score(y_test, y_pred))
    logger.info("ROC-AUC:   %.4f", roc_auc_score(y_test, y_prob))