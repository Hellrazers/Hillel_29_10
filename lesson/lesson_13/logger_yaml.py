import logging
import logging.config
import yaml


def setup_logging(config_path="logging_config.yaml"):
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
        logging.config.dictConfig(config)


if __name__ == "__main__":
    setup_logging()

    # Використання іменованого логера з конфігу
    logger = logging.getLogger("my_app")
    logger.debug("Детальне повідомлення (піде тільки в консоль)")
    logger.info("Інформаційне повідомлення (піде в консоль і в файл)")