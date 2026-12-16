# ChatGPT / Codex plugin package

[English](#english) · [Português brasileiro](#português-brasileiro)

## English

Build with Python 3.11+ after installing `requirements-dev.txt`:

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/build_plugin.py
```

Upload **`dist/feynman-to-english-chatgpt-0.1.0.zip`** to the OpenAI Plugins dashboard. `plugin.json` must be at the ZIP root, not inside an extra enclosing folder. Do not upload GitHub's source-code ZIP. Check the companion `.zip.sha256` file to verify the downloaded archive. To choose a destination, use `python scripts/build_plugin.py --output-dir /your/output/directory`.

The manifest identifies Michael Mascarenhas as the author and publisher. The directory uses the developer identity verified in your OpenAI account; select the matching identity in the portal. The package includes the original skill and its resources without changing the teaching instructions. It needs no MCP server, hooks, project account or runtime dependencies. Users' AI plans and workspace policies still apply.

Sign in to the [Plugins dashboard](https://platform.openai.com/plugins), upload the ZIP, inspect metadata and skill findings, and resolve any required corrections. Confirm the category available in the portal (the package uses Productivity), developer identity and country availability. The package requests no country restrictions; this does not override provider availability or policy. Submit for review, then publish the approved version. Uploading a ZIP or sharing this GitHub repository does not by itself create a public directory listing.

The package has local structural and automated validation only. Installation, activation, teaching behavior, voice and cross-provider transfers still need execution of the [manual evaluation cases](../tests/conversation.md). Do not describe them as tested until observed. Automated portal scanning and approval are separate from the local checks. The package is prepared for upload; acceptance is determined by the portal and review process.

Sources checked on 2026-12-16: [packaging](https://developers.openai.com/plugins/build/plugins), [submission](https://developers.openai.com/plugins/deploy/submission), [portable schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Português brasileiro

Depois de instalar `requirements-dev.txt`, execute os três comandos acima com Python 3.11+. Envie **`dist/feynman-to-english-chatgpt-0.1.0.zip`** no painel de Plugins da OpenAI. O `plugin.json` fica na raiz do ZIP, sem uma pasta externa adicional. Não use o ZIP de código-fonte do GitHub. O arquivo `.zip.sha256` permite verificar a integridade do download. A opção `--output-dir` escolhe o diretório de destino.

A autoria e o nome de desenvolvedor no manifesto são Michael Mascarenhas. A loja usa a identidade verificada da conta OpenAI; selecione a identidade correspondente no portal. O pacote inclui a skill original e seus recursos, preservando as instruções de ensino. Não exige MCP, hooks, conta própria do projeto nem dependências de execução. Planos de IA e políticas de workspace continuam aplicáveis.

Entre no [painel de Plugins](https://platform.openai.com/plugins), envie o ZIP, examine os resultados de metadados e skill e resolva as correções obrigatórias. Confira a categoria disponível no portal (o pacote utiliza Productivity), identidade do desenvolvedor e países. O pacote solicita ausência de restrições por país; isso não altera a disponibilidade ou as políticas do provedor. Submeta à revisão e publique a versão aprovada. Upload e compartilhamento do GitHub não criam uma listagem pública automaticamente.

O pacote passou apenas por validação estrutural e testes automatizados locais. Instalação, ativação, tutoria, voz e transferência entre provedores ainda exigem os [casos de avaliação manual](../tests/conversation.md). Só declare resultados efetivamente observados. A análise e a aprovação no portal são independentes das verificações locais. O pacote está preparado para upload; a aceitação depende do portal e da revisão. As fontes oficiais estão indicadas na seção em inglês.
