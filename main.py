import os
from validator import process_about_texts, save_results


def main():

    print("\n--- GEO DIRECTORY ENTITY EXTRACTOR ---\n")

    # Simulated scraped "About Us" text
    about_texts = [
        """
        Founded in 2012 by John Doe and Jane Smith.
        Acme Robotics provides warehouse robotics,
        logistics automation and supply chain analytics.
        """,

        """
        Established in 2018 by Michael Tan.
        DataCloud builds cloud data pipelines,
        AI analytics platforms and big data infrastructure.
        """,

        """
        Started in 2015 by Sarah Connor and Kyle Reese.
        Cyberdyne Systems develops AI defense systems,
        robotics engineering and automation technologies.
        """
    ]

    print(f"Collected business descriptions: {len(about_texts)}")

    print("\nRunning AI extraction + schema validation...\n")

    validated_data = process_about_texts(about_texts)

    print(f"Valid records: {len(validated_data)}")

    os.makedirs("data", exist_ok=True)

    save_results(validated_data)

    print("\nPipeline completed successfully.")
    print("Validated data saved to: data/validated_businesses.json\n")


if __name__ == "__main__":
    main()