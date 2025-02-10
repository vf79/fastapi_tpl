from dynaconf import Dynaconf


def get_settings():

    settings = Dynaconf(
        settings_files=["settings.toml", ".secrets.toml"],
        envvar_prefix="SP",
        environments=True,
        load_dotenv=False,
    )
    settings.env = "testing"
    return settings
