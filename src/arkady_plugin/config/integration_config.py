"""This file is used to hold the integration config for plugin testing."""

import os
import shutil
import subprocess  # ruff:ignore[suspicious-subprocess-import]

from packaging.version import Version
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_PLUGIN_NAMES = [
    "arkady-plugin",
    "arkady-plugin.exe",
    "arkady-plugin-darwin-amd64",
    "arkady-plugin-darwin-arm64",
    "arkady-plugin-linux-amd64",
    "arkady-plugin-linux-arm64",
    "arkady-plugin-windows-amd64.exe",
    "arkady-plugin-windows-arm64.exe",
]


def find_arkady_cli_path() -> str | None:
    configured_path = os.getenv("ARKADY_CLI_PATH")
    if configured_path:
        return configured_path

    for plugin_name in _PLUGIN_NAMES:
        cli_path = shutil.which(plugin_name)
        if cli_path:
            return cli_path

    return None


class IntegrationConfig(BaseSettings):
    arkady_cli_path: str = Field(default="", description="The path to the arkady cli")

    @field_validator("arkady_cli_path")
    @classmethod
    def validate_arkady_cli_path(cls, v: str) -> str:
        # find the arkady cli path
        if not v:
            v = find_arkady_cli_path()

            if not v:
                msg = "arkady cli not found"
                raise ValueError(msg)

        # check arkady cli version
        version = subprocess.check_output([v, "version"]).decode("utf-8")  # ruff:ignore[subprocess-without-shell-equals-true]

        try:
            version = Version(version)
        except Exception as e:
            msg = "arkady cli version is not valid"
            raise ValueError(msg) from e

        if version < Version("0.1.0"):
            msg = "arkady cli version must be greater than 0.1.0 to support plugin run"
            raise ValueError(
                msg,
            )

        return v

    model_config = SettingsConfigDict(env_file=".env", extra="allow")
