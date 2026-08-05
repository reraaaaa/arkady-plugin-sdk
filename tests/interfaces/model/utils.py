from collections.abc import Mapping

from arkady_plugin.core.model_factory import ModelFactory
from arkady_plugin.entities import I18nObject
from arkady_plugin.entities.model import ModelType
from arkady_plugin.entities.model.provider import (
    ModelProviderConfiguration,
    ModelProviderConfigurationExtra,
)
from arkady_plugin.interfaces.model.ai_model import AIModel


def prepare_model_factory(models: Mapping[ModelType, type[AIModel]]) -> ModelFactory:
    return ModelFactory(
        ModelProviderConfiguration(
            provider="test",
            label=I18nObject(en_us="test"),
            supported_model_types=list(models.keys()),
            configurate_methods=[],
            extra=ModelProviderConfigurationExtra(
                python=ModelProviderConfigurationExtra.Python(
                    provider_source="test",
                    model_sources=[],
                ),
            ),
        ),
        models=dict(models),
    )
