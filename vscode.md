# VSCode personal settings

## Extensions

```text
ms-python.debugpy
ms-python.python
ms-python.vscode-pylance
natizyskunk.sftp
redhat.vscode-yaml
samuelcolvin.jinjahtml
tamasfe.even-better-toml
yandeu.five-server
yzhang.markdown-all-in-one
```

Instalar as extensões:
```powershell
code --install-extension <extension>
```

Listar extensões instaladas:

```powershell
code --list-extensions --profile Python
```

## Settings
Criar na pasta .vscode o arquivo settings.json com o codigo:
```json
{
    "files.eol": "\n",
    "terminal.integrated.shellIntegration.enabled": false,
    "python.terminal.activateEnvironment": false,
	"editor.rulers": [
        { "column": 80, "color": "#27AE60" },
        { "column": 120, "color": "#10B3C1" }
    ],
    "editor.minimap.enabled": false,
    "editor.renderWhitespace": "all",
    "files.trimFinalNewlines": true,
    "files.trimTrailingWhitespace": true,
    "files.insertFinalNewline": true,
    "[python]": {
        "diffEditor.ignoreTrimWhitespace": false,
        "editor.formatOnType": true,
        "editor.wordBasedSuggestions": "off"
    },
    "[markdown]": {
        "files.trimTrailingWhitespace": false
    },
    "[makefile]":{
        "editor.autoIndent": "advanced",
        "editor.detectIndentation": true,
        "editor.tabSize": 4
    },
    "[yaml]": {
        "files.encoding": "utf8",
        "editor.insertSpaces": true,
        "editor.tabSize": 2,
        "editor.autoIndent": "keep",
        "diffEditor.ignoreTrimWhitespace": false,
        "editor.quickSuggestions": {
            "other": true,
            "comments": false,
            "strings": true
        },
    },
    "redhat.telemetry.enabled": true,
    "files.associations": {
        "*.html": "jinja-html"
    },
    "emmet.includeLanguages": {
        "jinja-html": "html"
    },
    "yaml.schemas": {
        "https://squidfunk.github.io/mkdocs-material/schema.json": "mkdocs.yml"
    },
    "yaml.customTags": [
        "!ENV scalar",
        "!ENV sequence",
        "!relative scalar",
        "tag:yaml.org,2002:python/name:material.extensions.emoji.to_svg",
        "tag:yaml.org,2002:python/name:material.extensions.emoji.twemoji",
        "tag:yaml.org,2002:python/name:pymdownx.superfences.fence_code_format"
    ]
}


```
# Config SFTP extension
Criar na pasta .vscode o arquivo sftp.json com o codigo:
```json
{
    "name": "My Server",
    "host": "<host>",
    "protocol": "sftp",
    "port": 22,
    "username": "<username>",
    "remotePath": "<remote_path>",
    "uploadOnSave": false,
    "useTempFile": false,
    "openSsh": true,
    "passphrase": true,
    "interactiveAuth": true,
    "privateKeyPath": "<private_key>",
    "ignore": [".vscode", ".git", ".DS_Store"]
}
```
