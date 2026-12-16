# Feynman to English

**Aprenda conversando. Compreenda através da lógica.**

[English](README.md) · [Skill](skills/feynman-to-english/SKILL.md) · [Privacidade](PRIVACY.md)

Tutor de inglês open source, independente de fornecedor de IA. Combina conversação natural, correção contextualizada, engenharia reversa do idioma, autoexplicação inspirada em Feynman, recuperação ativa e revisão espaçada. O par inicial é português brasileiro e inglês americano. O projeto não exige servidor ou API própria; o provedor de IA pode cobrar pelo uso.

## Metodologia

Converse sobre assuntos que você gosta. O tutor entende a ideia, corrige erros relevantes, explica brevemente a lógica, pede uma nova tentativa, verifica a compreensão quando necessário e retoma o assunto. Se a frase estiver correta, a conversa segue sem avaliações artificiais.

**Aluno:** Yesterday I go to the gym and work on my project.

**Tutor:** Consegui entender o que você quis dizer, mas seria melhor falar “Yesterday I **went** to the gym and **worked** on my project.” Como estamos falando de ontem, usamos o Simple Past. O *go* é irregular e o *work* recebe *-ed*. Tenta repetir a frase.

**Aluno:** Yesterday I went to the gym and worked on my project.

**Tutor:** Perfect! Do you understand why we made those changes?

**Aluno:** Yes, because I'm talking about the past.

**Tutor:** Exactly! What kind of project are you working on?

A gramática é uma ferramenta para compreender o idioma, não o objetivo final. A metodologia equilibra fala, escuta, leitura e escrita ao longo das sessões, revisa conhecimentos anteriores em novos contextos e acompanha a autonomia do aluno. O CEFR orienta estimativas, não certificações. A eficácia do conjunto ainda não foi validada experimentalmente.

## Como começar em um chat que aceite instruções

1. Baixe ou clone o repositório e abra `skills/feynman-to-english/`.
2. Anexe `SKILL.md`, `assets/progress.schema.json`, `assets/progress.template.json` e `references/persistence.md` à conversa. Se não houver upload, cole o conteúdo nas instruções do modelo.
3. Diga: **Use a skill fornecida como instruções de ensino. Vamos estudar inglês.**
4. Ao terminar, peça **Exportar progresso** e salve o JSON completo em um arquivo privado chamado `progress.json`.

## Instalação nativa

Copie a pasta inteira `skills/feynman-to-english`, incluindo assets e referência. Clonar o repositório por si só não instala a skill.

| Ambiente | Caminho documentado de instalação |
|---|---|
| Claude | ZIP contendo a pasta `feynman-to-english/`; importar nas skills personalizadas com execução de código habilitada |
| Claude Code | Copiar para `.claude/skills/feynman-to-english/`; invocar `/feynman-to-english` |
| Codex | Copiar para `.agents/skills/feynman-to-english/`; mencionar `$feynman-to-english` explicitamente |
| ChatGPT | Upload nativo de skill quando disponível na conta/workspace; caso contrário, anexar os recursos e solicitar o tutor explicitamente |
| Gemini CLI | Copiar para `.gemini/skills/feynman-to-english/` ou instalar a pasta local da skill com `gemini skills install` |
| Gemini Chat | Adaptar como Gem personalizado: usar o corpo da skill como instruções e adicionar os arquivos de apoio ao conhecimento; alternativamente, anexar no chat |
| Antigravity | Copiar para `.agents/skills/feynman-to-english/` no workspace |

**Status de verificação:** metadados, schema e testes Python são verificados localmente e no CI. Nenhuma avaliação completa de instalação, tutoria, voz ou transferência entre provedores foi concluída nesses ambientes. A tabela descreve a documentação dos fornecedores, não compatibilidade testada. Conta, configurações do workspace e versão do produto podem restringir a disponibilidade. Anexar instruções é uma alternativa, não ativação nativa da skill. Persistência de arquivos e avaliação de áudio exigem capacidades reais e autorização no ambiente escolhido.

É tecnicamente viável manter uma skill independente de fornecedor. O principal trabalho restante é avaliar seu comportamento, sem criar seis implementações do tutor. Preserve as instruções canônicas aqui, execute os [casos manuais](tests/conversation.md) em cada ambiente e registre harness/modelo/versão/data e resultados observados antes de declarar suporte. Estar no GitHub público não inclui a skill automaticamente em lojas. Uma futura distribuição no diretório da OpenAI pode exigir um pacote de plugin; esta versão inicial não inclui pacotes específicos por fornecedor.

Consulte as [fontes oficiais revisadas em 16/12/2026](README.md#native-installation).

## Como preservar e transferir o progresso

O template `assets/progress.template.json` inicia sem avaliações inventadas. Copie-o para um `progress.json` privado ou deixe o tutor gerar o primeiro checkpoint. O schema define preferências, estimativas por competência, conceitos, erros, vocabulário e revisões. Repetir uma frase corrigida não comprova domínio independente.

Ao trocar de IA, anexe a skill, seus arquivos de apoio e o checkpoint mais recente. Solicite a retomada da aula. Guarde uma cópia anterior antes de substituir o arquivo. Se houver acesso autorizado ao filesystem, o tutor poderá atualizar o estado seguindo o protocolo de persistência. Caso contrário, exporte e salve manualmente. Não há sincronização automática entre plataformas.

Validação local (Python 3.11+):

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate.py /caminho/privado/progress.json
python -m unittest discover -s tests -v
```

## Comandos úteis

| Comando | Comportamento |
|---|---|
| Vamos estudar inglês | Iniciar ou retomar a conversa |
| Conversa livre | Priorizar fluência |
| Me explica a lógica | Aprofundar uma estrutura |
| Quero praticar listening | Praticar escuta se houver áudio |
| Como estou evoluindo? | Resumir evidências |
| Exportar progresso | Gerar checkpoint portátil |
| Encerrar aula | Finalizar |

## Contribuição e referências

Consulte [CONTRIBUTING](CONTRIBUTING.md), os [cenários de avaliação](tests/conversation.md) e as [referências pedagógicas](README.md#research-foundations). As pesquisas fundamentam técnicas específicas, não garantem a eficácia deste produto. Não armazene informações pessoais no repositório público.

Licença [MIT](LICENSE). Sem vínculo com Richard Feynman, seus representantes ou fornecedores de IA. Versão candidata inicial 0.1.0; publicação nas lojas ainda pendente.
