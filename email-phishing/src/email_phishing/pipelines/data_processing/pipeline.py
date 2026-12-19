from kedro.pipeline import Pipeline, node, pipeline
from .nodes import preprocess_emails

def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(
            func=preprocess_emails,
            inputs="raw_emails",
            outputs="preprocessed_emails",
            name="preprocess_emails_node",
        ),
    ])