"""scripts/opencode/config_models.py: model names and the resource tree follow the spec."""

from __future__ import annotations

import sys
import importlib.util
from types import ModuleType
from typing import Any
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[2] / "scripts" / "opencode" / "config_models.py"


@pytest.fixture(scope="module")
def config_models() -> ModuleType:
    spec = importlib.util.spec_from_file_location("config_models", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["config_models"] = module
    spec.loader.exec_module(module)
    return module


def operation(tag: str, *client_path: str, unwrap: bool = False) -> dict[str, Any]:
    op: dict[str, Any] = {"tags": [tag], "x-opencode-client-path": list(client_path), "responses": {}}
    if unwrap:
        op["x-opencode-unwrap-data"] = True
    return op


CONFIG = """\
organization:
  name: opencode
readme:
  title: x
resources:
  # <ferrule:models> written by scripts/opencode/config_models.py
  # </ferrule:models>
  generate:
    methods:
      text:
        endpoint: post /api/generate
        skip_test_reason: "kept"
  permission:
    methods:
      reply: post /api/permission/{id}/reply
    subresources:
      request_:
        methods:
          list: get /api/permission/request
  gone:
    methods:
      list: get /api/gone
"""


def test_an_encoded_schema_with_a_decoded_twin_keeps_its_suffix(config_models: ModuleType) -> None:
    names = frozenset({"Artifact.ProviderID", "Artifact.ProviderIDEncoded", "Config.InfoEncoded"})
    assert config_models.python_name("Artifact.ProviderIDEncoded", names) == "ArtifactProviderIDEncoded"
    assert config_models.python_name("Artifact.ProviderID", names) == "ArtifactProviderID"
    assert config_models.python_name("Config.InfoEncoded", names) == "ConfigInfo"
    assert config_models.python_name("Session.NotFoundErrorEncoded", names) == "SessionNotFoundErrorBody"


def test_the_resource_tree_follows_the_spec(config_models: ModuleType) -> None:
    spec = {
        "paths": {
            "/api/generate/text": {"post": operation("generate", "text")},
            "/api/permission/{id}/reply": {"post": operation("permission", "reply")},
            "/api/permission/request": {"get": operation("permission", "request", "list")},
            "/api/permission/request/{id}": {"get": operation("permission", "request", "get")},
            "/api/experimental/blob/{blobID}": {"get": operation("experimental", "blob", "get", unwrap=True)},
            "/api/session/{id}/context": {"get": operation("session", "contextRaw")},
        }
    }

    result = config_models.apply(CONFIG, spec)

    assert result.split("# </ferrule:models>\n", 1)[1] == (
        "  generate:\n"
        "    methods:\n"
        "      text:\n"
        "        endpoint: post /api/generate/text\n"
        '        skip_test_reason: "kept"\n'
        "  permission:\n"
        "    methods:\n"
        "      reply: post /api/permission/{id}/reply\n"
        "    subresources:\n"
        "      request_:\n"
        "        methods:\n"
        "          list: get /api/permission/request\n"
        "          get: get /api/permission/request/{id}\n"
        "  experimental:\n"
        "    subresources:\n"
        "      blob:\n"
        "        methods:\n"
        "          get:\n"
        "            endpoint: get /api/experimental/blob/{blobID}\n"
        "            unwrap_response: data\n"
        "  session:\n"
        "    methods:\n"
        "      context_raw: get /api/session/{id}/context\n"
    )
    assert config_models.apply(result, spec) == result


def test_an_operation_without_a_client_path_is_an_error(config_models: ModuleType) -> None:
    spec = {"paths": {"/api/x": {"get": {"tags": ["x"], "responses": {}}}}}
    with pytest.raises(config_models.ModelsError, match="get /api/x"):
        config_models.apply(CONFIG, spec)
