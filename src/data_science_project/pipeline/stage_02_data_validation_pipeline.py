from data_science_project import logger
from data_science_project.components.data_validation import DataValidation
from data_science_project.config.configuration import ConfigurationManager

STAGE_NAME = "Data Validation Stage"


class DataValidationTrainingPipeline:
    def initiate_data_validation(self):
        config = ConfigurationManager()
        data_validation_config = config.get_data_validation_config()
        data_validation = DataValidation(config=data_validation_config)
        if not data_validation.validate_all_columns():
            raise ValueError("Data validation failed, see the log for details")


if __name__ == "__main__":
    try:
        logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<")
        obj = DataValidationTrainingPipeline()
        obj.initiate_data_validation()
        logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx=========x")
    except Exception:
        logger.exception("Data validation failed")
        raise
