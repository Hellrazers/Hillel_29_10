import logging
import logging.config

logging.config.fileConfig('logging_config.ini')

# # Використання логера
logger = logging.getLogger('sampleLogger')

logger.debug('massage DEBUG')
logger.info('massage INFO')
logger_2 = logging.getLogger('ownLogger')
logger_2.info('loger_2 INFO MASASGE')