from data_science_project import logger
from data_science_project.pipeline.stage_01_data_ingestion_pipeline import (
    DataIngestionTrainingPipeline,
)
from data_science_project.pipeline.stage_02_data_validation_pipeline import (
    DataValidationTrainingPipeline,
)

STAGE_NAME = "Data Ingestion Stage"
try:
    logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<")
    obj = DataIngestionTrainingPipeline()
    obj.initiate_data_ingestion()
    logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx=========x\n")
except Exception:
    logger.exception("Data ingestion failed")
    raise

STAGE_NAME = "Data Validation Stage"
try:
    logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<")
    obj = DataValidationTrainingPipeline()
    obj.initiate_data_validation()
    logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx=========x\n")
except Exception:
    logger.exception("Data validation failed")
    raise
