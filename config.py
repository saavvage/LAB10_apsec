import os
import yaml
from dotenv import load_dotenv
import hvac  # клиент для HashiCorp Vault

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Загружаем .env, если есть
env_path = os.path.join(BASE_DIR, ".env")
if os.path.exists(env_path):
    load_dotenv(env_path)


def load_config_from_file():
    config_path = os.path.join(BASE_DIR, "config.yaml")
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_secrets_from_env():
    return {
        "SECRET_KEY": os.getenv("SECRET_KEY"),
        "DB_PASSWORD": os.getenv("DB_PASSWORD"),
    }


def load_secrets_from_vault():
    """
    Читает секреты из Vault (kv v2 по пути secret/data/app)
    """
    vault_addr = os.getenv("VAULT_ADDR", "http://127.0.0.1:8200")
    vault_token = os.getenv("VAULT_TOKEN")

    client = hvac.Client(url=vault_addr, token=vault_token)

    # пример пути: secret/data/app
    read_response = client.secrets.kv.v2.read_secret_version(path="app")
    data = read_response["data"]["data"]

    return {
        "SECRET_KEY": data.get("SECRET_KEY"),
        "DB_PASSWORD": data.get("DB_PASSWORD"),
    }


def get_settings():
    config = load_config_from_file()

    use_vault = os.getenv("USE_VAULT", "false").lower() == "true"
    if use_vault:
        secrets = load_secrets_from_vault()
    else:
        secrets = load_secrets_from_env()

    config.update(secrets)
    return config
