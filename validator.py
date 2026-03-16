import json
import logging
from typing import List

from schema import BusinessInfo
from llm_extractor import extract_business_info
from pydantic import ValidationError


logging.basicConfig(
    filename="validation_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def validate_business_data(about_text: str):
    """
    Send text to LLM, validate response using Pydantic,
    and return structured data if valid.
    """

    llm_output = extract_business_info(about_text)

    if llm_output is None:
        logging.error("LLM returned invalid JSON.")
        return None

    try:
        validated = BusinessInfo(**llm_output)
        return validated.model_dump()

    except ValidationError as e:
        logging.error(f"Validation failed: {e}")
        return None


def process_about_texts(about_text_list: List[str]):
    """
    Process multiple business descriptions.
    """

    validated_results = []

    for text in about_text_list:

        result = validate_business_data(text)

        if result:
            validated_results.append(result)

    return validated_results


def save_results(data, output_file="data/validated_businesses.json"):
    """
    Save validated structured data to JSON file.
    """

    with open(output_file, "w") as f:
        json.dump(data, f, indent=4)


if __name__ == "__main__":

    # Example scraped text (simulating Phase 1 output)
    about_texts = [
        """
        Founded in 2012 by John Doe and Jane Smith.
        The company specializes in warehouse robotics,
        logistics automation and supply chain analytics.
        """,

        """
        Started in 2018 by Michael Tan.
        The company develops cloud data pipelines
        and AI driven analytics tools.
        """
    ]

    validated_data = process_about_texts(about_texts)

    save_results(validated_data)

    print("Validated data saved successfully.")