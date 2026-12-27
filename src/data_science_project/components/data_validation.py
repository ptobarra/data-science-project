import pandas as pd

from data_science_project import logger
from data_science_project.entity.config_entity import DataValidationConfig


class DataValidation:
    def __init__(self, config: DataValidationConfig) -> None:
        self.config = config

    def validate_all_columns(self) -> bool:

        validation_status = True

        data = pd.read_csv(self.config.unzip_data_dir)
        all_cols = list(data.columns)

        all_schema = self.config.all_schema  # {column name: expected dtype}

        # columns in the CSV that are not in the schema
        for col in all_cols:
            if col not in all_schema:
                validation_status = False
                logger.error(f"Unexpected column: '{col}'")

        # columns in the schema that are missing from the CSV or have the wrong type
        for col, expected_dtype in all_schema.items():
            if col not in all_cols:
                validation_status = False
                logger.error(f"Missing column: '{col}'")
            elif str(data[col].dtype) != expected_dtype:
                validation_status = False
                logger.error(
                    f"Wrong dtype for '{col}': "
                    f"expected {expected_dtype}, got {data[col].dtype}"
                )

        with open(self.config.STATUS_FILE, "w") as f:
            f.write(f"Validations status: {validation_status}")

        return validation_status
