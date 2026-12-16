# Claude directory submission / Submissão ao diretório Claude

## English

The Claude plugin is committed at `plugins/feynman-to-english`. Submit this folder, not the repository root. The root contains Python development scripts, development dependencies and repository agent instructions that do not belong in a community directory plugin.

Use the following source values in the portal:

- Repository: `https://github.com/Michaelmascarenhas90/feynman-to-english`
- Plugin path: `plugins/feynman-to-english`
- Branch: `main`

Alternatively, paste the [plugin folder URL](https://github.com/Michaelmascarenhas90/feynman-to-english/tree/main/plugins/feynman-to-english) into Repository; the portal can populate path and branch. Local commits must be pushed to GitHub before the portal can read them. Validate the latest commit after changing the source. If an existing submission has already locked its repository and folder, the new folder needs its own submission.

The submitted folder contains nine files: its `.claude-plugin/plugin.json`, a square 512px PNG at `.claude-plugin/icon.png`, a bilingual usage README, MIT license, privacy page and the four canonical skill resources. It contains no executable files, hooks, package lists, code, agent instructions or development setup commands. The icon is imported into the listing only on initial save/submission according to the portal's validation report; check the listing preview before continuing.

The canonical skill remains under the repository's root `skills/`. Treat the copy inside `plugins/` as generated output. To rebuild and verify it from the repository root:

```bash
python scripts/build_claude_plugin.py
python scripts/build_claude_plugin.py --check
python -m unittest discover -s tests -v
```

With Claude Code available, also run:

```bash
claude plugin validate --strict ./plugins/feynman-to-english
```

A native manifest check does not replace the portal's directory checks, security review or behavioral evaluation. Do not claim installation, conversational behavior or audio compatibility until tested. No verification status for an organization is implied by this bundle.

Sources: [submit a plugin](https://claude.com/docs/plugins/submit), [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist), [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference). Reviewed on 2026-12-16, together with the portal report provided by the maintainer.

## Português brasileiro

O plugin da Claude está em `plugins/feynman-to-english`. Submeta essa pasta, e não a raiz do repositório. A raiz contém scripts Python, dependências de desenvolvimento e instruções para agentes de manutenção que não pertencem ao pacote comunitário submetido.

No portal, informe o repositório acima, **Plugin path: `plugins/feynman-to-english`** e **Branch: `main`**, ou cole o link da pasta. O portal só consegue ler os commits depois do push para o GitHub. Valide novamente o commit mais recente. Se uma submissão anterior já fixou repositório e pasta, a nova pasta exige uma submissão própria.

A pasta contém nove arquivos: manifesto, PNG quadrado de 512px, README de uso bilíngue, licença MIT, página de privacidade e os quatro recursos originais da skill. Não inclui executáveis, hooks, listas de pacotes, código, instruções de agentes de manutenção nem comandos de preparação do ambiente. Conforme o relatório do portal, o ícone é importado para a listagem apenas no primeiro salvamento/submissão; confira a prévia antes de continuar.

A skill canônica continua em `skills/` na raiz. A cópia em `plugins/` é um artefato gerado; os comandos acima regeneram o pacote e conferem sua igualdade com a fonte. O CI verifica essa igualdade para impedir divergências.

A validação nativa do manifesto não substitui as verificações do portal, revisão de segurança nem avaliação pedagógica. Instalação, conversação e áudio só devem ser declarados testados depois de observados. O pacote não pressupõe que a organização seja verificada. As fontes oficiais estão na seção em inglês.
